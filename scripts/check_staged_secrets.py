#!/usr/bin/env python3
"""Scan staged Git files for credential-like content and sensitive file paths."""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import PurePosixPath

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAMPLE_SUFFIXES = (".example", ".sample", ".template", ".dist")
SENSITIVE_NAMES = {
    ".netrc",
    ".npmrc",
    ".pypirc",
    "credentials",
    "credentials.json",
    "credentials.yaml",
    "credentials.yml",
    "secrets.json",
    "secrets.toml",
    "secrets.yaml",
    "secrets.yml",
    "application_default_credentials.json",
    "id_rsa",
    "id_ed25519",
    "id_ecdsa",
    "id_dsa",
    "private_key",
    "privatekey",
}
SENSITIVE_EXTENSIONS = {
    ".pem",
    ".key",
    ".p12",
    ".pfx",
    ".ppk",
    ".jks",
    ".keystore",
    ".sqlite",
    ".sqlite3",
    ".db",
    ".dump",
    ".bak",
    ".backup",
    ".log",
}
PLACEHOLDER_RE = re.compile(
    r"(?i)(?:your[_-]|example|sample|placeholder|change[_-]?me|replace[_-]?me|dummy|redacted|xxxxx|<[^>]+>|\$\{)"
)
ASSIGNMENT_RE = re.compile(
    r"""(?ix)\b(?:api[_-]?key|access[_-]?token|refresh[_-]?token|client[_-]?secret|aws[_-]?secret[_-]?access[_-]?key|secret(?:[_-]access)?[_-]?key|secret|password|passwd|auth[_-]?token|token)\b\s*[:=]\s*["']?(?P<value>[A-Za-z0-9_./+=:@-]{8,})"""
)
CONTENT_PATTERNS = (
    ("private key", re.compile(r"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----")),
    ("AWS access key", re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b")),
    ("GitHub token", re.compile(r"\b(?:github_pat_[A-Za-z0-9_]{20,}|gh[pousr]_[A-Za-z0-9]{20,})\b")),
    ("GitLab token", re.compile(r"\bglpat-[A-Za-z0-9_-]{20,}\b")),
    ("Slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{15,}\b")),
    ("Stripe secret key", re.compile(r"\bsk_(?:live|test)_[A-Za-z0-9]{12,}\b")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("npm token", re.compile(r"\bnpm_[A-Za-z0-9]{30,}\b")),
    ("Bearer token", re.compile(r"\bBearer\s+[A-Za-z0-9._~-]{16,}\b")),
    ("JWT", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b")),
    ("URL with embedded credentials", re.compile(r"://[^/\s:@]+:[^/\s@]+@")),
)


def path_issue(path: str) -> str | None:
    normalized = path.replace("\\", "/")
    parts = {part.lower() for part in PurePosixPath(normalized).parts}
    basename = PurePosixPath(normalized).name.lower()

    if parts.intersection({".venv", "venv", "__pycache__", "node_modules", ".pytest_cache"}):
        return "environment or generated files"
    if basename.startswith(".env."):
        if basename.endswith(SAMPLE_SUFFIXES):
            return None
        return "environment file"
    if basename == ".env":
        return "environment file"
    if basename.endswith(SAMPLE_SUFFIXES):
        return None
    if basename in SENSITIVE_NAMES:
        return "credential/configuration file"
    if basename.endswith(".env"):
        return "environment file"
    if ".aws" in parts and basename in {"config", "credentials"}:
        return "AWS credentials"
    if ".docker" in parts and basename == "config.json":
        return "Docker registry credentials"
    if basename.startswith(("service-account", "service_account")) and basename.endswith(".json"):
        return "service-account credentials"
    if PurePosixPath(basename).suffix in SENSITIVE_EXTENSIONS:
        return "private key, local data, backup, or log file"
    return None


def content_issues(text: str) -> list[tuple[int, str]]:
    findings: list[tuple[int, str]] = []
    for line_number, line in enumerate(text.splitlines(), start=1):
        for label, pattern in CONTENT_PATTERNS:
            if pattern.search(line):
                findings.append((line_number, label))
        assignment = ASSIGNMENT_RE.search(line)
        if assignment and not PLACEHOLDER_RE.search(assignment.group("value")):
            findings.append((line_number, "credential-like assignment"))
    return findings


def staged_paths() -> list[str]:
    result = subprocess.run(
        ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMRT", "--no-renames", "-z"],
        cwd=ROOT,
        check=True,
        stdout=subprocess.PIPE,
    )
    return [os.fsdecode(path) for path in result.stdout.split(b"\0") if path]


def main() -> int:
    try:
        paths = staged_paths()
    except (OSError, subprocess.CalledProcessError) as error:
        print(f"Secret scan could not inspect the Git index: {error}", file=sys.stderr)
        return 2

    if not paths:
        print("Secret scan: no staged files.")
        return 0

    findings: list[str] = []
    for path in paths:
        reason = path_issue(path)
        if reason:
            findings.append(f"{path}: blocked path ({reason})")
            continue

        result = subprocess.run(
            ["git", "show", f":{path}"],
            cwd=ROOT,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        if result.returncode:
            print(f"Secret scan could not read staged file: {path}", file=sys.stderr)
            return 2
        if b"\0" in result.stdout:
            continue
        text = result.stdout.decode("utf-8", errors="replace")
        for line_number, label in content_issues(text):
            findings.append(f"{path}:{line_number}: possible {label}")

    if findings:
        print("Secret scan blocked this commit:", file=sys.stderr)
        for finding in findings:
            print(f"  {finding}", file=sys.stderr)
        print("Remove or replace the sensitive staged data; rotate any exposed credentials.", file=sys.stderr)
        return 1

    print(f"Secret scan passed: {len(paths)} staged file(s) checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

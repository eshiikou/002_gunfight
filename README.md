# 002_gunfight

色違いのうんちキャラクターで敵と戦う、PC・スマートフォン対応のブラウザーゲームです。

## 起動方法

Python 3.10 以降を用意し、PowerShell で次を実行します。

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## 操作方法

- PC: WASD／矢印キーで移動、マウスで照準、クリックまたはスペースキーで発射
- スマートフォン: 画面下の方向ボタンで移動、発射ボタンで最も近い敵を攻撃

敵の弾や接触を避けながら敵を倒し、できるだけ長く生き残りましょう。

## Streamlit Community Cloud

GitHub にこのフォルダーの内容を `eshiikou/002_gunfight` として公開した後、Streamlit Community Cloud でリポジトリを選び、メインファイルを `app.py` に指定してデプロイします。

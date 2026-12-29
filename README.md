# 002_gunfight

色違いのうんちキャラクターで敵と戦う、PC・スマートフォン対応のブラウザーゲームです。弾は自動で連射され、狙う方向は自分で操作します。

## 起動方法

Python 3.10 以降を用意し、PowerShell で次を実行します。

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## 操作方法

- PC: WASD／矢印キーで移動、マウスで照準
- スマートフォン: 画面左下の方向ボタンで移動、右下の照準スティックで狙う方向を操作

弾は自動で大きめのうんち弾を連射します。フィールドの小さな壁はキャラクターや弾をさえぎります。時間がたつほど敵の数と移動速度が上がり、約25秒後から体力が多く三方向へ攻撃するボスも登場します。敵を5体倒すごとに、拡散・貫通・爆発・衛星弾・バリア・凍結の特殊能力から1つを選べます。敵の攻撃や接触を避けながら、できるだけ長く生き残りましょう。

## Streamlit Community Cloud

GitHub の `main` ブランチを Streamlit Community Cloud に接続し、メインファイルに `app.py` を指定してデプロイします。Community Cloud の Private アプリ枠を使い切っている場合は、公開範囲を変更するか、利用可能なプランが必要です。

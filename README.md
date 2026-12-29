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

弾は自動で大きめのうんち弾を連射します。5体倒すごとにゲームが一時停止し、連射速度・弾の大きさ・移動速度から能力を選べます。敵の弾や接触を避けながら、できるだけ長く生き残りましょう。

## Streamlit Community Cloud

GitHub にこのフォルダーの内容を `eshiikou/002_gunfight` として公開した後、Streamlit Community Cloud でリポジトリを選び、メインファイルを `app.py` に指定してデプロイします。

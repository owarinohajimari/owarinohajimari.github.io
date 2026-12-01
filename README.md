# 終わりの始まり。 Official website

https://owarinohajimari.github.io/

## 更新方法

メンバーの名前・担当・掲載順・リンクと共有用情報は `site-data.json` を編集します。配列の順番が掲載順になります。`site-data.js` は生成物なので直接編集しません。

変更後にリポジトリ内で `python3 build.py` を実行し、更新された `site-data.json`、`site-data.js`、`index.html` をまとめてコミットしてください。Pythonの標準機能だけで実行できます。

- `index.template.html`: ページ構造の原本。共有設定は生成時にデータから埋め込みます。
- `script.js`: 一覧の表示処理。
- `style.css`: 現行のデザイン。
- `links.js`: 旧形式。現行ページでは読み込みません。今後の変更は `site-data.json` に記載してください。

2026-12-02: 表示デザインを維持して管理データを統合し、SNS共有設定を補完。

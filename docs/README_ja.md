<p align="center"><img src="../assets/logo.png" width="112" alt="ZellijKnowledge"></p>

# ZellijKnowledge

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [简体中文](README_zh-CN.md) · **日本語** · [한국어](README_ko.md) · [Türkçe](README_tr.md)

## 概要

ZellijKnowledge はテキストベースの PDF を検索可能な断片に変換し、文書・ページ番号を正確に示します。TF-IDF と任意のローカル MiniLM 埋め込みを使用し、回答生成や有料 LLM API は不要です。OCR と本番向けサンドボックスはありません。許可された文書のみ使用してください。

**Python 3.12 · TF-IDF · MiniLM · Streamlit · SQLite**

![ZellijKnowledge — プロジェクト概要](../assets/dashboard.png)

## 使い方・デモ

- [ブラウザ版デモを開く](https://abdelbarakh.github.io/ZellijKnowledge/app/)
- [完全な技術ドキュメント](../README.md)

**Python 3.12 · Windows PowerShell**

リポジトリのルートディレクトリで実行します：

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:ZELLIJ_ALLOW_UPLOADS = "1"
.\.venv\Scripts\python.exe -m streamlit run app.py
```


## ライセンス

[MIT](../LICENSE)

---

この日本語版は英語の完全なドキュメントを補足する紹介です。インストール、構成、テスト、セキュリティ上の制約、最新の変更は英語 README を参照してください。

[英語ドキュメント](../README.md)

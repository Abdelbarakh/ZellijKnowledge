<p align="center"><img src="../assets/logo.png" width="112" alt="ZellijKnowledge"></p>

# ZellijKnowledge

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · **简体中文** · [日本語](README_ja.md) · [한국어](README_ko.md) · [Türkçe](README_tr.md)

## 项目简介

ZellijKnowledge 将文本型 PDF 转化为可检索段落，并精准标注文档和页码。采用 TF-IDF 和可选的本地 MiniLM 向量嵌入，无需生成式回答或付费 LLM API。不提供 OCR 或生产级沙箱；仅使用已授权文档。

**Python 3.12 · TF-IDF · MiniLM · Streamlit · SQLite**

![ZellijKnowledge — 项目介绍](../assets/dashboard.png)

## 快速体验

- [打开网页版演示](https://abdelbarakh.github.io/ZellijKnowledge/app/)
- [完整技术文档](../README.md)

**Python 3.12 · Windows PowerShell**

在仓库根目录中：

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:ZELLIJ_ALLOW_UPLOADS = "1"
.\.venv\Scripts\python.exe -m streamlit run app.py
```


## 许可证

[MIT](../LICENSE)

---

本地化简介是英文完整文档的补充。安装步骤、架构、测试、安全限制及最新更改以英文 README 为准。

[英文文档](../README.md)

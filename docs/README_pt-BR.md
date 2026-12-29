<p align="center"><img src="../assets/logo.png" width="112" alt="ZellijKnowledge"></p>

# ZellijKnowledge

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · **Português (Brasil)** · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · [Türkçe](README_tr.md)

## Visão geral

ZellijKnowledge transforma PDFs textuais em trechos pesquisáveis com referências precisas de documento e página. Usa TF-IDF e embeddings MiniLM locais opcionais, sem gerar respostas nem usar API LLM paga. Sem OCR ou sandbox de produção; use apenas documentos autorizados.

**Python 3.12 · TF-IDF · MiniLM · Streamlit · SQLite**

![ZellijKnowledge — Visão geral do projeto](../assets/dashboard.png)

## Introdução e demonstração

- [Abrir demonstração web](https://abdelbarakh.github.io/ZellijKnowledge/app/)
- [Documentação técnica completa](../README.md)

**Python 3.12 · Windows PowerShell**

Na raiz do repositório:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:ZELLIJ_ALLOW_UPLOADS = "1"
.\.venv\Scripts\python.exe -m streamlit run app.py
```


## Licença

[MIT](../LICENSE)

---

Esta introdução localizada complementa a documentação completa em inglês, que é a referência para instalação, arquitetura, testes, limites de segurança e atualizações.

[Documentação em inglês](../README.md)

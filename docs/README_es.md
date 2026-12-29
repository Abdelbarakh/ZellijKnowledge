<p align="center"><img src="../assets/logo.png" width="112" alt="ZellijKnowledge"></p>

# ZellijKnowledge

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · **Español** · [Português (Brasil)](README_pt-BR.md) · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · [Türkçe](README_tr.md)

## Descripción

ZellijKnowledge convierte PDF de texto en fragmentos buscables con referencias precisas al documento y a la página. TF-IDF y embeddings MiniLM locales opcionales, sin generación de respuestas ni API LLM de pago. No incluye OCR ni aislamiento de producción; usa solo documentos autorizados.

**Python 3.12 · TF-IDF · MiniLM · Streamlit · SQLite**

![ZellijKnowledge — Descripción del proyecto](../assets/dashboard.png)

## Inicio y demostración

- [Abrir demo web](https://abdelbarakh.github.io/ZellijKnowledge/app/)
- [Documentación técnica completa](../README.md)

**Python 3.12 · Windows PowerShell**

Desde la raíz del repositorio:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:ZELLIJ_ALLOW_UPLOADS = "1"
.\.venv\Scripts\python.exe -m streamlit run app.py
```


## Licencia

[MIT](../LICENSE)

---

Esta introducción localizada complementa la documentación completa en inglés, que es la referencia para instalación, arquitectura, pruebas, límites de seguridad y cambios recientes.

[Documentación en inglés](../README.md)

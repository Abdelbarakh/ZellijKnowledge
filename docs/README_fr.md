<p align="center"><img src="../assets/logo.png" width="112" alt="ZellijKnowledge"></p>

# ZellijKnowledge

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · **Français** · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · [Türkçe](README_tr.md)

## Présentation

ZellijKnowledge transforme les PDF textuels en passages recherchables avec références précises aux documents et pages. TF-IDF et embeddings MiniLM locaux optionnels, sans génération de réponses ni API LLM payante. Pas d'OCR ni de sandbox de production ; utilisez uniquement des documents autorisés.

**Python 3.12 · TF-IDF · MiniLM · Streamlit · SQLite**

![ZellijKnowledge — Présentation du projet](../assets/dashboard.png)

## Démarrage et démonstration

- [Ouvrir la démo web](https://abdelbarakh.github.io/ZellijKnowledge/app/)
- [Documentation technique complète](../README.md)

**Python 3.12 · Windows PowerShell**

Depuis la racine du dépôt :

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:ZELLIJ_ALLOW_UPLOADS = "1"
.\.venv\Scripts\python.exe -m streamlit run app.py
```


## Licence

[MIT](../LICENSE)

---

Cette introduction localisée complète la documentation anglaise intégrale, qui reste la référence pour l'installation, l'architecture, les tests, les limites de sécurité et les mises à jour.

[Documentation anglaise](../README.md)

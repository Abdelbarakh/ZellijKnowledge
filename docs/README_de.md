<p align="center"><img src="../assets/logo.png" width="112" alt="ZellijKnowledge"></p>

# ZellijKnowledge

[English](../README.md) · [العربية](README_ar.md) · **Deutsch** · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · [Türkçe](README_tr.md)

## Überblick

ZellijKnowledge macht textbasierte PDFs als durchsuchbare Passagen mit Dokument- und Seitenangaben verfügbar. TF-IDF und optional lokale MiniLM-Embeddings liefern nachvollziehbare Treffer; keine generierten Antworten und keine kostenpflichtige LLM-API. Kein OCR oder produktionsreifer Sandbox-Schutz; nur erlaubte Dokumente verwenden.

**Python 3.12 · TF-IDF · MiniLM · Streamlit · SQLite**

![ZellijKnowledge — Projektübersicht](../assets/dashboard.png)

## Starten und ausprobieren

- [Browser-Demo öffnen](https://abdelbarakh.github.io/ZellijKnowledge/app/)
- [Vollständige technische Dokumentation](../README.md)

**Python 3.12 · Windows PowerShell**

Im Stammverzeichnis des Repositorys:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:ZELLIJ_ALLOW_UPLOADS = "1"
.\.venv\Scripts\python.exe -m streamlit run app.py
```


## Lizenz

[MIT](../LICENSE)

---

Diese lokalisierte Einführung ergänzt die vollständige englische Dokumentation. Installationsschritte, Architektur, Tests, Sicherheitsgrenzen und aktuelle Änderungen sind dort maßgeblich.

[Englische Dokumentation](../README.md)

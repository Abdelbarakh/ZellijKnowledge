<p align="center"><img src="../assets/logo.png" width="112" alt="ZellijKnowledge"></p>

# ZellijKnowledge

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · **한국어** · [Türkçe](README_tr.md)

## 개요

ZellijKnowledge는 텍스트 기반 PDF를 검색 가능한 구절로 변환하고 정확한 문서와 페이지를 표시합니다. TF-IDF와 선택적 로컬 MiniLM 임베딩을 사용하며 답변 생성이나 유료 LLM API가 필요 없습니다. OCR과 프로덕션 샌드박스는 없으며 승인된 문서만 사용하세요.

**Python 3.12 · TF-IDF · MiniLM · Streamlit · SQLite**

![ZellijKnowledge — 프로젝트 소개](../assets/dashboard.png)

## 실행 및 데모

- [브라우저 데모 열기](https://abdelbarakh.github.io/ZellijKnowledge/app/)
- [전체 기술 문서](../README.md)

**Python 3.12 · Windows PowerShell**

저장소 루트 디렉터리에서 실행하세요:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:ZELLIJ_ALLOW_UPLOADS = "1"
.\.venv\Scripts\python.exe -m streamlit run app.py
```


## 라이선스

[MIT](../LICENSE)

---

이 현지화 소개는 영문 전체 문서를 보완합니다. 설치, 아키텍처, 테스트, 보안 제한 및 최신 변경 사항은 영문 README를 기준으로 확인하세요.

[영문 문서](../README.md)

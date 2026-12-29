<p align="center"><img src="../assets/logo.png" width="112" alt="ZellijKnowledge"></p>

# ZellijKnowledge

[English](../README.md) · [العربية](README_ar.md) · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · **Türkçe**

## Genel bakış

ZellijKnowledge, metin tabanlı PDF dosyalarını belge ve sayfa bilgisi içeren aranabilir pasajlara dönüştürür. TF-IDF ve isteğe bağlı yerel MiniLM gömmeleri, açıklanabilir arama sonuçları sağlar. Üretilmiş yanıt veya ücretli LLM API'si yoktur. OCR ve üretim düzeyinde sandbox koruması bulunmaz; yalnızca yetkili olduğunuz belgeleri kullanın.

**Python 3.12 · TF-IDF · MiniLM · Streamlit · SQLite**

![ZellijKnowledge — Proje görünümü](../assets/dashboard.png)

## Başlatma ve deneme

- [Tarayıcı demosunu aç](https://abdelbarakh.github.io/ZellijKnowledge/app/)
- [Tam teknik dokümantasyon](../README.md)

**Python 3.12 · Windows PowerShell**

Depo kök dizininde:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:ZELLIJ_ALLOW_UPLOADS = "1"
.\.venv\Scripts\python.exe -m streamlit run app.py
```


## Lisans

[MIT](../LICENSE)

---

Bu yerelleştirilmiş giriş, İngilizce teknik dokümantasyonu tamamlar. Kurulum, mimari, testler, güvenlik sınırları ve güncel değişiklikler için İngilizce belge esas alınır.

[İngilizce dokümantasyon](../README.md)

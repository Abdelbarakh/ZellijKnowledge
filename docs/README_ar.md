<p align="center"><img src="../assets/logo.png" width="112" alt="ZellijKnowledge"></p>

# ZellijKnowledge

[English](../README.md) · **العربية** · [Deutsch](README_de.md) · [Français](README_fr.md) · [हिन्दी](README_hi.md) · [Español](README_es.md) · [Português (Brasil)](README_pt-BR.md) · [简体中文](README_zh-CN.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · [Türkçe](README_tr.md)

## نظرة عامة

<p dir="rtl">يحوّل ZellijKnowledge ملفات PDF النصية إلى مقاطع قابلة للبحث مع مراجع دقيقة للمستند والصفحة. يستخدم TF-IDF وتمثيلات MiniLM محلية اختيارية دون توليد أجوبة أو واجهة LLM مدفوعة. لا يدعم OCR أو عزلاً إنتاجياً؛ استخدم مستندات مصرحاً بها فقط.</p>

**Python 3.12 · TF-IDF · MiniLM · Streamlit · SQLite**

![ZellijKnowledge — عرض المشروع](../assets/dashboard.png)

## التشغيل والتجربة

- [فتح النسخة التفاعلية](https://abdelbarakh.github.io/ZellijKnowledge/app/)
- [التوثيق التقني الكامل](../README.md)

**Python 3.12 · Windows PowerShell**

من المجلد الرئيسي للمستودع:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:ZELLIJ_ALLOW_UPLOADS = "1"
.\.venv\Scripts\python.exe -m streamlit run app.py
```


## الترخيص

[MIT](../LICENSE)

---

هذه مقدمة مترجمة تكمل التوثيق الإنجليزي الكامل، وهو المرجع المعتمد للتثبيت والبنية والاختبارات وحدود الأمان والتحديثات.

[التوثيق بالإنجليزية](../README.md)

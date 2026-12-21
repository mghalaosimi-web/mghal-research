# الفهرس الرئيسي لمنظومة المصادر الأكاديمية المجانية — مشروع WAYNAH (v1.0)

**تاريخ الإصدار:** 2026-12-21  
**المستودع المستهدف:** `https://github.com/mghalaosimi-web/mghal-research` (`research/waynah/`)  
**المسار المقترح داخل المستودع:** `research/waynah/free-ecosystem/` (دون تعديل أو حذف الملفات السابقة أو الخطة الحاكمة `v2.1`).

## قائمة الملفات العشرة المسلّمة

| # | اسم الملف | الصيغة | الوصف المختصر | الحالة |
| --- | --- | --- | --- | --- |
| 1 | `free-research-platforms-catalog-v1.0.md` | Markdown | دليل 18 منصة بحثية وقواعد بيانات مجانية وشروطها وحدود API لتحديثات 2025–2026 | مكتمل |
| 2 | `open-access-journals-catalog-v1.0.md` | Markdown | دليل 18 مجلة محكمة مفتوحة الوصول + 18 مصدراً دولياً ويمنياً رسمياً | مكتمل |
| 3 | `free-fulltext-source-inventory-v1.0.csv` | CSV (UTF-8-SIG) | 35 دراسة وتقريراً رسمياً ومجموعة بيانات متاحة مجاناً وقانونياً (A–N) | مكتمل (أولي قابل للتوسيع) |
| 4 | `paywalled-and-unavailable-sources-v1.0.csv` | CSV (UTF-8-SIG) | 12 مصدراً مدفوعاً أو غير متاح أو مستبعداً مع البدائل القانونية | مكتمل |
| 5 | `fourteen-domain-free-search-strategy-v1.0.md` | Markdown | استعلامات بحث عربية وإنجليزية منفصلة لكل مجال من المجالات الأربعة عشر | مكتمل |
| 6 | `free-search-execution-log-v1.0.csv` | CSV (UTF-8-SIG) | 18 عملية بحث نُفذت فعلياً في 2026-12-21 مع النتائج الحقيقية | مكتمل |
| 7 | `aleryani-41-free-access-audit-v1.0.csv` | CSV (UTF-8-SIG) | تدقيق المرجع الأب `Aleryani (2020)` و6 سجلات مرشحة + 35 صفاً بانتظار إرفاق ملف Crosswalk المحلي | جزئي (يتطلب الملف المحلي) |
| 8 | `free-evidence-coverage-matrix-v1.0.md` | Markdown | مصفوفة تغطية الأدلة المجانية وتشخيص الفجوات (فجوة حرجة في G) | مكتمل |
| 9 | `free-research-transition-report-v1.0.md` | Markdown | تقرير صريح بما اكتمل وما بقي متعذراً وخطوات الانتقال المجانية | مكتمل |
| 10 | `free-research-master-index-v1.0.md` | Markdown | هذا الفهرس الرئيسي الذي يربط جميع الملفات التسعة السابقة | مكتمل |

## ضوابط استخدام هذه الحزمة
- لا تُدرج أي دراسة من `paywalled-and-unavailable-sources-v1.0.csv` كدليل تحليلي للنص الكامل ما لم يُعثر لها لاحقاً على نسخة قانونية مجانية.
- تحقق يدوياً من أسماء المؤلفين وأحجام العينات داخل ملفات PDF المذكورة قبل الاقتباس النهائي في المخطوطة.
- جميع ملفات CSV مشفرة بـ`UTF-8-SIG` لفتح النصوص العربية بشكل سليم في Excel وGoogle Sheets وأدوات Python/R.


## الملفات الإضافية المرفقة داخل هذه الحزمة المضغوطة
| المسار | الوصف |
| --- | --- |
| `README.md` | دليل التثبيت والرفع المباشر إلى مستودع `mghal-research` |
| `open-access-search-queries.json` | استعلامات المجالات الأربعة عشر بصيغة JSON جاهزة للأتمتة |
| `scripts/run_openalex_waynah.py` | سكربت Python للاستعلام من OpenAlex API (متوافق مع حدود 2026) |
| `scripts/run_crossref_waynah.py` | سكربت Python للاستعلام من Crossref Polite Pool (متوافق مع حدود 2025/2026) |
| `scripts/audit_aleryani_crosswalk.py` | سكربت Python لتدقيق ملف الدراسات الـ41 المحلي آلياً عبر Crossref + OpenAlex |

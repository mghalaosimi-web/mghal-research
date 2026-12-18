# WAYNAH — Database-Specific Query Adaptation Guide v1.0

**Research ID:** MGHAL-RESEARCH-002  
**Date:** 2026-12-18  
**Governing strategy:** search-protocol-v1.0.md  
**Scope:** Fourteen domains A–N; English and Arabic; core period 2010–2026, with foundational works retained regardless of year.

## 1. Shared query architecture

The search protocol's conceptual groups should be run as parallel streams:
- **Yemen-specific:** geography/context terms + one domain concept group.
- **Regional/Arabic:** Arab/Arabic/Middle East or country-group terms + domain concepts.
- **International methods:** domain methods/technical concepts without Yemen restriction, to capture transferable models and methods.

Do not require “Yemen” in every international methods query; doing so would miss foundational GIS, information retrieval, usability, security and platform research.

## 2. Field syntax by database

| Database | Main search field | Typical syntax pattern | Notes |
|---|---|---|---|
| Scopus | TITLE-ABS-KEY | TITLE-ABS-KEY((Yemen OR Yemeni) AND (...)) | Use quoted phrases, parentheses and proximity operators only where supported; test wildcard syntax before execution. |
| Web of Science Core Collection | Topic | TS=((Yemen OR Yemeni) AND (...)) | Topic includes title, abstract, author keywords and Keywords Plus; document selected indexes. |
| IEEE Xplore | All Metadata | (Yemen OR Yemeni) AND (...) | Use advanced search fields and filters; split long queries into domain batches if Boolean limits are reached. |
| ACM Digital Library | Title/Abstract/Keywords | (Yemen OR Yemeni) AND (...) | Use Advanced Search; save exact field scope and content-type filter. |
| ScienceDirect | Title, abstract, keywords | ("Yemen" OR "Yemeni") AND (...) | Split broad queries; publisher result counts are not equivalent to Scopus/WoS indexing. |
| SpringerLink | Full text / title metadata options | Yemen AND (...) | Record the exact search mode; broad full-text search may retrieve noise. |
| Google Scholar | Broad scholarly index | "Yemen" "digital payments" OR "mobile money" | Record exact query and result window; do not treat its estimated count as a deduplicated total. |
| Crossref | Bibliographic metadata/API | query.bibliographic plus year/type filters | DOI metadata discovery only; abstracts and subject tagging may be sparse. |
| OpenAlex | Works API | search plus publication-date filter | Save cursor and raw JSON; query semantics differ from Scopus/WoS. |
| Semantic Scholar | Paper search | Search phrases and fields | Useful discovery and citation graph; not a substitute for comprehensive indexed database search. |

The syntax patterns above are templates, not executed searches. Adapt and test each query in the actual database interface, then store the literal executed string.

## 3. Domain query blocks

The following query blocks complement, rather than replace, the English/Arabic domain queries in the governing search protocol.

### A — Geography, places and addresses
English:
("geographic information retrieval" OR gazetteer OR geocoding OR "reverse geocoding" OR toponym OR "point of interest" OR POI OR "administrative boundaries" OR "spatial data quality")

Arabic:
("أسماء الأماكن" OR العناوين OR "نقاط الاهتمام" OR "الترميز الجغرافي" OR "نظم المعلومات الجغرافية" OR "الحدود الإدارية")

### B — Local commerce and markets
English:
("e-commerce" OR marketplace OR "local retail" OR "merchant discovery" OR "small business" OR SME OR "price transparency" OR "product availability")

Arabic:
("التجارة الإلكترونية" OR الأسواق OR المتاجر OR التجار OR "المشروعات الصغيرة" OR "شفافية الأسعار")

### C — Cross-border trade and assisted purchasing
English:
("cross-border e-commerce" OR "international online shopping" OR "assisted purchasing" OR "buying agent" OR customs OR import OR parcel forwarding)

Arabic:
("التجارة العابرة للحدود" OR "الشراء الدولي" OR "الشراء بالوساطة" OR الجمارك OR الاستيراد OR "تجميع الشحنات")

### D — Payments and financial services
English:
("mobile money" OR e-wallet OR "electronic money" OR "digital payment" OR fintech OR "payment interoperability" OR "financial inclusion" OR remittance)

Arabic:
("المحافظ الإلكترونية" OR "النقود الإلكترونية" OR "الدفع الإلكتروني" OR التكنولوجيا المالية OR الشمول المالي OR الحوالات)

### E — Orders, delivery and shipping
English:
("last-mile delivery" OR courier OR "parcel delivery" OR e-fulfillment OR logistics OR shipping OR "cash on delivery" OR "shipment tracking")

Arabic:
("الميل الأخير" OR التوصيل OR الشحن OR الطرود OR "التخليص الجمركي" OR "تتبع الشحنات" OR "الدفع عند الاستلام")

### F — Education, training and academic resources
English:
("online learning" OR e-learning OR "digital education" OR "open educational resources" OR "course discovery" OR TVET OR "academic information access")

Arabic:
("التعليم الإلكتروني" OR "التعلم عن بعد" OR "الموارد التعليمية المفتوحة" OR التدريب OR "التعليم التقني والمهني")

### G — Tourism, travel and accommodation
English:
("online travel" OR "tourism platform" OR "hotel booking" OR accommodation OR "destination information" OR "travel services" OR "tourism information systems")

Arabic:
("الحجز الفندقي" OR "منصات السفر" OR السياحة OR الإقامة OR "المعلومات السياحية" OR "حجز الرحلات")

### H — Digital services and virtual products
English:
("digital services" OR "virtual goods" OR "digital content" OR subscriptions OR "software as a service" OR "digital marketplace" OR "online freelancing")

Arabic:
("الخدمات الرقمية" OR "المنتجات الافتراضية" OR الاشتراكات OR "المحتوى الرقمي" OR "العمل الحر عبر الإنترنت")

### I — Technology and electronics
English:
("consumer electronics" OR smartphone OR "device authenticity" OR counterfeit OR warranty OR "after-sales service" OR "used mobile phones")

Arabic:
("الأجهزة الإلكترونية" OR الهواتف الذكية OR الأجهزة المستعملة OR التقليد OR الضمان OR "خدمات ما بعد البيع")

### J — Professional and local services
English:
("local service marketplace" OR "professional service discovery" OR "provider verification" OR "on-demand services" OR "service quality" OR reputation)

Arabic:
("دليل الخدمات" OR "مقدمو الخدمات" OR الخدمات المهنية OR الحرفيون OR "التحقق من مقدمي الخدمة")

### K — Work and economic opportunities
English:
("digital labor platforms" OR freelancing OR "gig economy" OR "online employment" OR "job matching" OR "women's economic empowerment" OR "SME digital adoption")

Arabic:
("العمل الحر" OR "منصات العمل الرقمية" OR التوظيف OR "الفرص الاقتصادية" OR "تمكين المرأة اقتصادياً")

### L — Trust, governance and consumer protection
English:
("platform governance" OR "online consumer protection" OR "digital trust" OR "complaint resolution" OR "online fraud" OR "identity verification" OR "dispute resolution")

Arabic:
("حماية المستهلك" OR "الثقة الرقمية" OR "حوكمة المنصات" OR الشكاوى OR الاحتيال OR "حل النزاعات")

### M — UX, accessibility and digital inclusion
English:
("digital inclusion" OR "digital divide" OR usability OR accessibility OR "low bandwidth" OR "Arabic interface" OR "mobile usability" OR "assistive technology")

Arabic:
("الشمول الرقمي" OR "الفجوة الرقمية" OR سهولة الاستخدام OR "إمكانية الوصول" OR "ضعف الاتصال" OR "واجهة عربية")

### N — Privacy, security and integration
English:
("data protection" OR privacy OR cybersecurity OR "electronic identity" OR "digital identity" OR interoperability OR "API security" OR "data governance")

Arabic:
("حماية البيانات" OR الخصوصية OR الأمن السيبراني OR "الهوية الرقمية" OR التشغيل البيني OR "حوكمة البيانات")

## 4. Recommended run structure

Do not combine all 14 domains into one unmanageably broad query. Use at least:
1. Fourteen domain-specific English runs.
2. Fourteen domain-specific Arabic runs where the platform indexes Arabic text.
3. Four cross-cutting Yemen-context runs (digital access; conflict/infrastructure; consumer/legal; gender/inclusion).
4. Four international-method runs (GIS/POI; platform trust; accessibility/low bandwidth; digital payments/security).
5. Backward and forward citation chasing for eligible cornerstone papers.

Each run receives a unique ID and is recorded in the execution log. A search is complete only when the exact query, date, filters, result count and export are retained.

**Integrity statement:** This guide provides database-adapted query templates only. It does not claim that Scopus, Web of Science, IEEE Xplore, ACM DL or other databases have been searched.

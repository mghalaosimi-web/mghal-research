# Reproducible Search Strategy Pack

**Status:** Prepared for execution; these queries have NOT been run in Scopus, Web of Science, IEEE Xplore, ACM Digital Library, ScienceDirect, or SpringerLink. They are candidate strings to adapt to each database's current interface and indexing fields.

**Prepared:** 2026-12-18  
**Review topic:** Manipulation detection in Arabic mobile-wallet receipt screenshots, integrating image forensics, Arabic OCR, and messaging-app transformations.

## 1. Search blocks

### A — Receipt / financial document context
`receipt* OR invoice* OR "payment receipt" OR "transaction receipt" OR "proof of payment" OR "mobile wallet" OR "digital wallet" OR "payment screenshot" OR "bank transfer screenshot"`

### B — Manipulation / authenticity
`forg* OR tamper* OR manipul* OR authenticat* OR "image integrity" OR "document forgery" OR "document fraud" OR "copy-move" OR splicing OR "text replacement"`

### C — Arabic OCR / language
`Arabic OR "Arabic OCR" OR "Arabic text recognition" OR "right-to-left" OR RTL OR "mixed script" OR "Arabic document"`

### D — Image transformations / platforms
`screenshot* OR recompress* OR "JPEG compression" OR resampl* OR resizing OR cropping OR "messaging app*" OR WhatsApp OR Telegram OR "social media"`

### E — OCR / semantic validation
`OCR OR "optical character recognition" OR "information extraction" OR "key information extraction" OR "semantic validation" OR "document understanding"`

## 2. Database-specific candidate queries

The exact field syntax may need adjustment in the current database interface. Preserve the final executed query, filters, date/time, and result count for every run.

### Scopus
**Core forgery + receipt query**
```text
TITLE-ABS-KEY((receipt* OR invoice* OR "payment receipt" OR "transaction receipt" OR "mobile wallet" OR "payment screenshot") AND (forg* OR tamper* OR manipul* OR "document fraud" OR "image integrity" OR "copy-move" OR splicing))
```

**Arabic OCR + receipt query**
```text
TITLE-ABS-KEY((Arabic OR "right-to-left" OR "mixed script") AND (OCR OR "text recognition" OR "information extraction" OR "document understanding") AND (receipt* OR invoice* OR "financial document"))
```

**Transformation + screenshot query**
```text
TITLE-ABS-KEY((screenshot* OR receipt* OR "financial document") AND (recompress* OR "JPEG compression" OR resampl* OR resizing OR cropping OR WhatsApp OR Telegram OR "messaging app*"))
```

### Web of Science Core Collection
```text
TS=((receipt* OR invoice* OR "payment receipt" OR "transaction receipt" OR "mobile wallet" OR "payment screenshot") AND (forg* OR tamper* OR manipul* OR "document fraud" OR "image integrity" OR "copy-move" OR splicing))
```
```text
TS=((Arabic OR "right-to-left" OR "mixed script") AND (OCR OR "text recognition" OR "information extraction" OR "document understanding") AND (receipt* OR invoice* OR "financial document"))
```

### IEEE Xplore
Use **All Metadata** and run separately:
```text
("receipt" OR "invoice" OR "financial document" OR "payment screenshot") AND (forgery OR tampering OR manipulation OR authentication)
```
```text
(Arabic OR "Arabic OCR") AND (receipt OR invoice OR OCR OR "document understanding")
```
```text
(screenshot OR receipt OR invoice) AND (recompression OR "JPEG compression" OR resizing OR resampling OR WhatsApp OR Telegram)
```

### ACM Digital Library
Use the advanced search interface and search title/abstract/keywords where supported:
```text
(receipt OR invoice OR "payment screenshot" OR "mobile wallet") AND (forgery OR tampering OR manipulation OR authentication)
```
```text
(Arabic OR "right-to-left") AND (OCR OR "document understanding" OR "information extraction") AND (receipt OR invoice)
```

### ScienceDirect
Use title/abstract/keyword search:
```text
(receipt OR invoice OR "financial document") AND (forgery OR tampering OR image manipulation OR document fraud)
```
```text
(Arabic OCR OR Arabic document recognition OR multilingual OCR) AND (receipt OR invoice OR financial document)
```

### SpringerLink
```text
("receipt forgery" OR "document forgery" OR "financial document fraud" OR "image tampering") AND (receipt OR invoice OR screenshot)
```
```text
("Arabic OCR" OR "Arabic document understanding" OR "right-to-left text") AND (receipt OR invoice)
```

### Google Scholar (supplementary)
Run as separate queries; record the date, displayed result count (if shown), and the number of records actually screened:
- `"receipt dataset" forgery detection document`
- `"Find it again" receipt forgery dataset`
- `"Arabic" receipt OCR dataset`
- `"mobile wallet" receipt screenshot manipulation`
- `WhatsApp image recompression forensic detection`
- `"payment screenshot" fraud image manipulation`

### Crossref (metadata discovery, not a substitute for subject database searching)
Search exact titles and DOI metadata for candidate sources. Record query strings and retrieved identifiers. Crossref metadata search is not equivalent to a comprehensive full-text search.

### Semantic Scholar (supplementary discovery and citation chasing)
Search exact phrases and follow references/citations from directly relevant receipt-forgery sources. Record the seed paper, direction (backward/forward), date, and each new record.

## 3. Arabic-language query variants
Use these as supplementary queries where the database supports Arabic script reliably:
- `"كشف التلاعب" AND إيصالات AND المحافظ الإلكترونية`
- `"تزوير الإيصالات" AND الصور الرقمية`
- `"التعرف الضوئي على الحروف" AND الإيصالات العربية`
- `"كشف تزوير المستندات" AND "اللغة العربية"`
- `"لقطة شاشة" AND "محفظة إلكترونية" AND احتيال`

Arabic queries should be tested for tokenization and stemming behavior. Preserve the exact query as executed and do not assume English and Arabic searches have equivalent coverage.

## 4. Execution log requirements
For each database and each query, record:
1. Database/platform and interface.
2. Exact query copied from the search box.
3. Search date and time, including timezone.
4. Search fields and all filters (date, language, document type, subject area).
5. Number of results displayed and number exported.
6. Export filename, format, and export date.
7. Any access or export limitations.
8. Whether references/citations were searched separately.
9. Deduplication method and record identifiers retained.
10. Reviewer and any deviations from the protocol.

## 5. Search quality and reporting safeguards
- Do not combine result counts from different queries until duplicates are removed.
- Do not infer a database search count from Google result snippets.
- Do not label a source as included until title/abstract and full-text screening decisions are recorded.
- Search all databases actually available; report unavailable or inaccessible databases explicitly.
- If queries are revised, retain both the original and revised versions with a reason.
- Use citation chasing from direct receipt-forgery sources as a documented supplementary step.
- Do not invent result counts, screening totals, or PRISMA flow numbers.

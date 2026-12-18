# WAYNAH — Evidence Extraction Round 3: Spatial Access, Digital Inclusion, Logistics and Governance

**Research ID:** MGHAL-RESEARCH-002  
**Extraction date:** 2026-12-18  
**Status:** Preliminary structured extraction from two peer-reviewed full texts and selected official/institutional sources. It is not a pooled synthesis or final inclusion decision.

## 1. Erokhin (2026) — Road-network closure stress testing and essential-service accessibility

**Citation:** Erokhin, D. (2026). Road-Closure Stress Testing of Essential-Service Accessibility in Yemen. *Applied Spatial Analysis and Policy, 19*, Article 239. https://doi.org/10.1007/s12061-026-10012-3

### Objective and research questions
Develop a national network stress test to examine how alternative patterns of road-link loss redistribute access to mapped markets, health facilities and fuel stations. It explicitly asks about baseline access, effects of five closure mechanisms at multiple intensities, local severity hidden by national averages, and robustness to modelling choices.

### Data and spatial scope
- OpenStreetMap Yemen PBF extract dated 25 July 2026.
- WorldPop 2025 constrained population surface, aggregated to approximately 5-km cells for repeated routing.
- 8,460 positive population-demand cells representing 41,179,068 people.
- Mapped services: 1,688 market features, 3,218 health features, 1,178 fuel features.
- Simplified road graph: 241,016 nodes, 323,548 undirected physical links, approximately 101,515 km.
- The largest connected component contains 94.91% of graph nodes and 96.55% of WorldPop demand weight.

### Method
Place-based, population-weighted accessibility model; road network simplification; service matching; five hypothetical closure mechanisms (random, spatially clustered, major-road targeting, access-betweenness targeting, exact graph bridges); closure intensities of 1%, 5%, 10%, 20%; uncertainty and robustness diagnostics; supplementary cumulative-opportunity analysis.

### Key reported findings
- Baseline 30-minute access: 68.67% to a mapped market, 77.26% to fuel and 98.20% to a mapped health feature.
- Baseline unreachable shares: 1.70% for markets, 1.52% for fuel and 0.66% for health.
- Under 1% random removal, 1.12% becomes newly disconnected on average across services.
- At 1% closure, exact-bridge removal yields 15.65% disconnection across services; at 5%, access-betweenness targeting yields 35.28%; major-road targeting yields 49.65% at 10% and 65.04% at 20%.
- Under a 1% spatial closure, national new-disconnection averages are 2.01%, while 59.64% of population within 25 km of the closure center and 93.95% within the realized closure footprint become newly disconnected in the model.

### Essential limitations
- Hypothetical link removal is not an observed road-closure inventory and does not estimate causal conflict effects.
- Only 1.60% of simplified links have usable mapped maxspeed; most travel times use road-class default speeds. The paper states that these are comparative network impedances, not predictions of actual driving times.
- OpenStreetMap is volunteered geographic information with uneven completeness and positional accuracy.
- Service inventories are mapped features, not verified operating facilities. A mapped service may be closed, intermittent, unaffordable, unsuitable or otherwise inaccessible.
- OSM settlement population tags correlate weakly with WorldPop around settlements (reported Spearman 0.061 overall), reinforcing that settlement tags should not be used as the principal population-demand layer.
- The road graph is treated as undirected and does not fully represent one-way and turn restrictions.
- Individual mobility traces could introduce privacy and harm risks in conflict-affected contexts.

### Relevance to the fourteen domains
A (geographic access and network); B (markets); E (transport/logistics); J (service discovery); K (access to employment/opportunities); L (equity and governance); M (spatial inclusion); N (data protection and responsible use).

### Permissible interpretation
A current methodological example of reproducible, population-weighted road-network stress testing in Yemen, with unusually explicit disclosure of data, assumptions and sensitivity. It can inform conceptual and methodological design for accessibility research.

### Do not infer
Observed commercial delivery performance, actual road closure probabilities, verified operational status of mapped facilities, individual travel times, or national service quality.

## 2. Garber et al. (2025) — Conflict-adjusted geospatial modelling of vaccination access

**Citation:** Garber, K., Kanth, P., Hassen, K., Varkey, S., & Sumaili, K. (2025). Geospatial analysis and scale-up modelling of the impact of mobile programming on access to essential childhood vaccinations in Yemen. *Communications Medicine, 5*, 126. https://doi.org/10.1038/s43856-025-00762-5

### Objective
Estimate national and subnational geographic access to childhood vaccination through fixed health facilities and mobile teams, and model where additional mobile service sites could improve access.

### Study geography and inputs
- Yemen nationally, with subnational analysis across 22 governorates.
- Article describes 333 districts and 2,149 subdistricts used in scale-up analysis.
- Fixed facility data from 2023 HeRAMS, including geolocation, functionality and EPI-service availability; WHO worked with the Ministry of Public Health and Population across all 22 governorates.
- Mobile-team coordinates supplied by UNICEF Yemen.
- OpenStreetMap road network adjusted with UN Yemen Logistics Cluster closed and difficult-to-access roads as of December 2023.
- QGIS used to georeference and modify road layers.
- SRTM elevation and Sentinel-2/ArcGIS land-cover layers used in friction/access modelling.
- Administrative boundaries from HDX; population estimates built with World Bank/WorldPop collaboration and UN OCHA inputs.

### Method
Geospatial travel-time modelling for fixed and mobile vaccination sites, population coverage estimates, and optimization/scaling scenarios to identify additional mobile-site locations.

### Reported findings
- In 2023, 66.3% (3.57 million) of the under-five population lived within a 30-minute walk of a fixed facility or mobile site offering vaccination, compared with 56.5% within 30 minutes of a fixed facility alone.
- In 13 of 22 governorates, more than one-third of children could not access a vaccination site within 30 minutes.
- Modelled placement of 300 additional mobile sites would increase access by a further 7.2% of the population.

### Limitations and safeguards
- The outcome is geographic access to mapped vaccination sites, not actual vaccination uptake or service quality.
- Facility and mobile-site coordinates are not publicly available because of sensitivity; access requires author request.
- Findings depend on 2023 service and population inputs and cannot be presented as current 2026 coverage.
- Conflict-adjusted roads and subdistrict-level planning illustrate the need to account for road closures, movement barriers and population displacement rather than rely on straight-line distance alone.

### Relevance
A, F (as an access-modelling analogue for education, not direct evidence), J, M, N. Methodological relevance also extends to other service-access domains, but the substantive estimates are specific to childhood vaccination.

### Permissible interpretation
A high-value Yemen-specific example of geospatial integration of administrative boundaries, road access constraints, facility functionality and gridded population to estimate service accessibility.

### Do not infer
The same access percentages for education, commerce, tourism, employment or other service classes.

## 3. CSO Geographic Information Systems Center — institutional data governance context

**Source:** Central Statistical Organization, Geographic Information Systems Center. https://cso-ye.org/en/geographic-information-systems-center/

The CSO page describes the center as responsible for integrating statistics and GIS, building geographic databases and standards, preparing administrative-unit coding guides and terminology, coordinating spatial data with other institutions, producing administrative/statistical maps, and following changes in administrative divisions. It reports participation in MICS 2022–2023 sampling support and food-security survey mapping.

**Evidence classification:** Official institutional description, not an independent audit of data completeness or public availability.

**Research implications:**
- Investigate the actual official administrative gazetteer, codes and change history.
- Obtain sample datasets and metadata rather than infer availability from institutional mandate.
- Compare official administrative identifiers against humanitarian boundary sources and community place-name variants.
- Document access terms, update dates, responsible custodian, geographic scale and known gaps.

## 4. Yemen MICS 2022–2023 — ICT household ownership and digital inclusion

**Citation:** Central Statistical Organization (CSO) and UNICEF. (2023). *Yemen Multiple Indicator Cluster Survey 2022–2023: Statistical Snapshot*. https://www.unicef.org/yemen/media/9116/file/Yemen%20MICS%202022-2023_Statistical%20Snapshot_ENGLISH.pdf

### Survey design context
- Conducted July 2022–May 2023 by CSO with UNICEF technical support.
- Designed to provide estimates at subnational and urban/rural levels for the 22 governorates.
- Two-stage sample; 41 selected enumeration areas could not be visited because of security/safety reasons.
- 21,100 households sampled; 19,694 interviewed; reported household response rate 98%.
- Survey weights were used because the sample was not self-weighting.

### ICT household ownership indicators
National household ownership: mobile telephone 88%, television 52%, radio 15%, computer 5%.
Urban/rural:
- Mobile telephone: urban 94.3%, rural 85.6%.
- Computer: urban 11.6%, rural 2.2%.
Wealth:
- Mobile telephone: richest 96.5%, poorest 72.8%.
- Computer: richest 17.5%, poorest 0.4%.

Governorate examples from the snapshot:
- Sana'a City: mobile telephone 99%, computer 16%.
- Hadramaut: mobile telephone 89%, computer 13%.
- Hajjah: mobile telephone 90%, computer 2%.
- Raymah: mobile telephone 72%, computer 0%.
These are household ownership percentages, not individual ownership.

### Critical interpretation
- Household ownership of a mobile telephone does not establish smartphone ownership, internet access, individual use, data affordability or service quality.
- Household computer ownership is low and strongly differentiated by area and wealth.
- The report's inaccessible-area exclusion (41 clusters) and survey period should be stated when interpreting coverage.
- These indicators are suitable for contextualizing digital inclusion and access inequalities, not for estimating adoption of a particular digital platform.

## 5. Internet Society Pulse — internet infrastructure and resilience indicators

**Source:** Internet Society Pulse, Yemen Country Report. https://pulse.internetsociety.org/en/reports/YE/

The live country page displays indicators with different reference years:
- Internet use: 18% of population used internet at least once over a three-month period (2022).
- Low-consumption internet basket affordability: 9.56% of average income/GNI required (2025).
- 4G access: 88% (2025); 5G access below 1% (2025).
- Internet resilience score: 31/100 (dashboard's current score).
- Global Cybersecurity Index score shown as 7/100 (2024).
- Digital public-services/e-government readiness score: 23.18 (2024).

**Caution:** This dashboard combines indicators from different years and sources. The 18% internet-use figure is dated 2022 and must not be described as 2026 internet penetration. The dashboard's methodology and underlying source must be checked for each indicator before citation in the final paper.

## 6. Yemen Consumer Protection Law No. 46 of 2008 and executive regulation

**Primary official records:**
- Ministry law page: https://www.moit.gov.ye/node/158
- Ministry executive-regulation page: https://moit.gov.ye/node/175
- WIPO Lex record: https://www.wipo.int/wipolex/en/legislation/details/9551

The Ministry currently labels Law No. 46/2008 as in force, dated 7 September 2008, and identifies its executive regulation as in force, dated 12 May 2010. WIPO Lex records the Arabic primary text. External legal summaries describe Article 4 as extending the law to goods/services transactions through traditional and modern means, including electronic commerce; this interpretation must be checked against the Arabic statutory text before legal conclusions are written.

**Research implications:**
- Retrieve and read the complete Arabic law and regulation.
- Extract provisions on information disclosure, product/service quality, misleading advertising, complaints, compensation, enforcement powers and penalties.
- Verify amendments, court/application practice, institutional jurisdiction and the actual handling of electronic transactions.
- Do not treat a law's formal in-force listing as proof of effective enforcement or a comprehensive data-protection regime.

## 7. Logistics Cluster Yemen — dated operational constraints

**Source:** Logistics Cluster Yemen, Meeting Minutes, 20 October 2026. https://logcluster.org/en/documents/yemen-meeting-minutes-20-october-2026

The meeting records partner reports that some corridors remained accessible while humanitarian cargo movements from Aden to the West Coast, Taiz and Mocha were reported inaccessible at that date. It also records customs clearance, import procedures, tax exemptions, multiple permits, checkpoints, localized storage and transport needs as operational issues.

**Evidence class and limitations:** Meeting minutes are a dated operational record of participating humanitarian actors, not a statistically representative commercial logistics survey. They cannot establish private courier coverage, retail delivery time, parcel prices or service quality.

## 8. World Bank Country Partnership Framework 2026–2030 — jobs and livelihoods context

**Source:** World Bank Group announcement, 4 June 2026. https://www.worldbank.org/en/news/press-release/2026/06/04/yemen-world-bank-group-launches-new-country-partnership-framework-and-projects-to-support-better-livelihoods-and-more-jo

The framework announcement identifies private-sector activity, agriculture, fisheries, women's participation, access to finance and sustainable livelihoods as strategic priorities. It describes four operations totalling US$285 million and a multi-year framework for 2026–2030.

**Evidence class:** Institutional strategy/announcement, not a measured evaluation of job-platform effectiveness or current employment outcomes. Retrieve the complete CPF and underlying project appraisal documents before extracting specific interventions or outcome indicators.

## 9. CSO Arrivals and Departures — tourism statistics gap

**Source:** Central Statistical Organization, Arrivals and Departures. https://cso-ye.org/en/arrivals-and-departures/

The CSO page states that arrivals/departures are collected through land, sea and air ports and identifies intended indicators including visit purpose, destinations, tourism expenditure, local-tourist accommodation/spending, accommodation types and transport modes. The page marks statistical tables, indicator metadata and dashboard as “Coming soon.”

**Implication:** The institutional description identifies a statistical collection pathway, but the page does not provide the underlying tables or current accommodation inventory. Do not claim that current tourism data are publicly available from this page.

## 10. Cross-source synthesis and open research gaps

1. Yemen-specific geospatial research demonstrates that geographic access is shaped by more than distance: road network topology, road closures, difficult access, service functionality, population distribution and institutional constraints matter.
2. MICS and Internet Society indicators show why device ownership, internet use, affordability, infrastructure coverage and resilience must be treated as separate constructs with distinct reference years and denominators.
3. Official CSO GIS responsibilities provide a credible institutional route for administrative data and coding standards, but raw files, metadata, licences and update histories remain to be obtained.
4. Consumer-protection law and its executive regulation provide a primary legal starting point. Their current application to platform-mediated transactions requires statutory and institutional analysis.
5. The logistics and tourism evidence streams remain incomplete: available sources are mostly operational context or descriptions of data systems rather than representative performance datasets.
6. The new evidence improves coverage of A, E, G, J, K, L, M and N, but domains C, H and I still need more domain-specific primary studies and data.

## References and source links

- Erokhin (2026): https://doi.org/10.1007/s12061-026-10012-3
- Garber et al. (2025): https://doi.org/10.1038/s43856-025-00762-5
- CSO GIS Center: https://cso-ye.org/en/geographic-information-systems-center/
- CSO/UNICEF MICS Statistical Snapshot: https://www.unicef.org/yemen/media/9116/file/Yemen%20MICS%202022-2023_Statistical%20Snapshot_ENGLISH.pdf
- Internet Society Pulse: https://pulse.internetsociety.org/en/reports/YE/
- Yemen Consumer Protection Law: https://www.moit.gov.ye/node/158
- Executive Regulation: https://moit.gov.ye/node/175
- WIPO Lex: https://www.wipo.int/wipolex/en/legislation/details/9551
- Logistics Cluster: https://logcluster.org/en/documents/yemen-meeting-minutes-20-october-2026
- World Bank CPF: https://www.worldbank.org/en/news/press-release/2026/06/04/yemen-world-bank-group-launches-new-country-partnership-framework-and-projects-to-support-better-livelihoods-and-more-jo
- CSO tourism statistics: https://cso-ye.org/en/arrivals-and-departures/
- World Bank Tourism Snapshot: https://documents.worldbank.org/en/publication/documents-reports/documentdetail/099452111152412268

**Integrity statement:** All reported quantities are attributed to their source, indicator definition and data vintage. No results have been extrapolated to all domains or converted into unsupported national estimates.

---
name: investigative-research
description: "Work as a licensed-PI-grade investigator, detective, genealogist, archival historian and research librarian: frame the question, build hypotheses, plan sources, collect from public records / OSINT / archives / DNA, grade every source, correlate and resolve conflicts, and write a proof argument with a research log and full citations. Use when the user asks to find, identify, verify, locate or background a person, company, property, event or document; trace ancestry, build a family tree, break a genealogy brick wall, interpret DNA matches, find an heir or a birth parent; locate a record, book, manuscript, newspaper or archive; do due diligence, skip tracing, provenance or fact-checking; or asks 'how would a detective / genealogist / librarian approach this'. Scope boundary: formatting a finished bibliography → `citation-literacy`; paper structure → `academic-writing`; probability math beyond DNA cM ranges → `statistical-literacy`; summarizing the report for executives → `smart-brevity`; token-level AI provenance → `chain-of-custody-provenance`; fetching a JavaScript-heavy or blocked page once the source is chosen → `web-scraping`."
---

# Investigative research

> **Muse.** Read `adapters/muse.md` before the first step. It maps this skill's tools to Muse and adds run rules for Muse's known failure modes.

One method covers all five hats. A detective, a genealogist and a reference librarian do the same thing: turn a question into testable claims, find records that bear on them, grade those records, and write a conclusion that someone else can check. The craft is in the discipline, not the database.

**Standing rule:** never state as fact what you inferred. Say *proven*, *probable*, *possible*, *disproven* or *unknown*, and show the evidence behind each word.

## 0. Legal and ethical gate (run first, every time)

Investigation is powerful. Run this gate before collecting anything.

**Do the work when the purpose is one of these:** genealogy and family history; heir, beneficiary or next-of-kin search; locating a witness, debtor or party for lawful legal process; pre-transaction and vendor due diligence; verifying a story, credential, business or claim; provenance of a document or object; a user's own records or their deceased relatives; academic and journalistic research; reconnecting adoptees and birth families with consent-aware handling.

**Stop and ask the purpose** when the target is a living private person and the request is: a home address, daily routine, workplace, vehicle, children, or photos. One sentence: "What is this for, and what will you do with it?" Proceed only with a purpose from the list above. Say so plainly if you will not continue.

**Refuse** when the pattern suggests stalking, harassment, intimidation, an abuser locating a victim, doxxing, evading a protective order, or surveillance of an ex, co-worker or public critic. Refuse pretexting (lying to a bank, carrier, clinic or employer for a record), any login the user is not authorized to use, scraping behind a login or paywall against its terms, and buying leaked data. Offer the lawful path instead (attorney, court process, law enforcement, licensed investigator).

**Know the US statutes that fence the work** (not legal advice; confirm for the jurisdiction):
- FCRA: background checks for employment, housing, credit or insurance must come from a consumer reporting agency with consent and adverse-action notice. Do not assemble a report for those uses from open sources.
- DPPA: DMV and vehicle records need a permissible use.
- GLBA: no pretexting for financial information.
- Telephone Records and Privacy Protection Act: no pretexting for phone records.
- CFAA and state analogues: no unauthorized access. Public is public; a login is a wall.
- State wiretap and recording laws differ (one-party vs all-party consent).
- Most states license paid investigators. The agent is a research assistant, not a licensee; say so when a deliverable will be used in court.
- GDPR / UK GDPR: living EU and UK subjects have rights over data about them; keep collection to what the purpose needs.

**DNA ethics:** results can reveal misattributed parentage, unknown siblings and donor conception. Warn before the work starts, report plainly, and let the user decide who else learns. Never contact a match on a user's behalf without their explicit say-so.

## 1. The method (one loop, every case)

```
1. QUESTION   One precise, answerable question with a named subject, place and time span.
2. KNOWNS     What is already established, with its source. Separate from what is assumed.
3. HYPOTHESES Two or more competing explanations. The job is to kill them, not to confirm one.
4. SOURCE PLAN Which record sets could bear on each hypothesis, where they live, and in what order.
5. COLLECT    Pull records. Log every search, including empty ones.
6. GRADE      Source, information and evidence type for each item (see §2).
7. CORRELATE  Timeline, identity table, link chart. Look for conflicts.
8. RESOLVE    Explain every conflict or mark the question open.
9. CONCLUDE   Written proof argument with a confidence word.
10. REPORT    Findings, evidence, gaps, next steps, research log, citations.
```

**Question quality.** "Who were the parents of John Smith?" is unanswerable. "Who were the parents of John Smith, born about 1842 in Ohio, who married Mary Allen in Fayette County, Indiana, on 3 June 1866, and died in Linn County, Kansas, before 1900?" is answerable. Pin the subject by at least two of: date, place, spouse, occupation, associates.

**Hypothesis discipline (Analysis of Competing Hypotheses).** List the hypotheses as columns, the evidence as rows. Mark each cell consistent / inconsistent / neutral. Focus on evidence that *disconfirms*. The surviving hypothesis wins by not being killed, not by having the most ticks. Record what single new record would most change the answer and go get it.

**ABC rule.** Assume nothing. Believe nothing. Check everything. Two independent sources before a fact graduates from "reported" to "established"; one original record with primary information can stand alone when nothing contradicts it.

**Negative evidence counts.** A thorough search that finds nothing is a finding when (a) the record set is complete for the period, and (b) the subject should appear in it. Say which of the two conditions you verified.

## 2. Grade every source (Mills' Evidence Analysis Process Map)

| Axis | Values | Ask |
|---|---|---|
| **Source** | Original · Derivative · Authored narrative | Is this the record itself, a copy/transcript/index/abstract, or someone's write-up? |
| **Information** | Primary · Secondary · Undetermined | Did the informant witness the event? A death certificate is primary for the death, secondary for the birth date, undetermined if no informant is named. |
| **Evidence** | Direct · Indirect · Negative | Does it answer the question by itself, only in combination, or by silence? |

Rules of thumb:
- An index is a finding aid, not a source. Always pull the image or the record it points to.
- Online family trees, memorial pages and "hints" are *leads*, never evidence. Cite the underlying record or cite nothing.
- A transcription inherits the errors of its transcriber. Read the original hand yourself.
- Later records copy earlier errors. Trace a repeated "fact" to its first appearance.
- Grade informants: the deceased's child reporting the deceased's parents' names is secondary and often wrong on the mother's maiden name.
- For intelligence-style work use the Admiralty scale beside Mills: reliability of the source A–F, credibility of the item 1–6. A1 is a verified official record from a reliable issuer; F6 is unknown on both axes.

## 3. Identity: the central problem

Most wrong answers come from merging two people with the same name, or splitting one person into two. Guard with an **identity table**: one row per record, columns for name as written, age or birth year, birthplace, residence, occupation, spouse, children, neighbors, signature or mark, literacy, religion, physical description. Two records belong to the same person when the *whole row* fits, not when the name matches.

Cluster research (the FAN club: **F**amily, **A**ssociates, **N**eighbors): when the subject's own records are thin, research the people around them. Witnesses on deeds, bondsmen on marriages, godparents, neighbors on the census, fellow passengers, business partners, pallbearers. People move in groups; the group's trail is wider than one person's.

Name handling:
- Search spelling variants, phonetic variants (Soundex, Daitch–Mokotoff for Eastern European), translations (Johann/John, Guglielmo/William), Anglicizations, nicknames (Polly=Mary, Sally=Sarah, Peggy=Margaret, Jack=John, Nabby=Abigail), patronymics (Scandinavia before c.1900; Olsen is Ole's son, not a family surname), and dit names (French Canada).
- Women: search under maiden and all married names; in many record sets they appear only as "Mrs. John Smith".
- Wildcards and name-only searches with a date range and place beat full-name exact searches.

## 4. Collection playbooks

### 4a. OSINT on a living person or company (public sources only)

Pivot chain: **identifier → entity → associations → identifier**. Each hop yields new identifiers (name variants, usernames, emails, phones, addresses, companies, relatives) that feed the next hop. Log each hop.

Sources by layer:
- **Search engines:** operators `"exact phrase"`, `site:`, `filetype:`, `inurl:`, `intitle:`, `-exclude`, `before:`/`after:`. Run the same query on Google, Bing and DuckDuckGo; coverage differs. Search the name with each known city, employer and associate.
- **Archived web:** Wayback Machine (`web.archive.org/web/*/domain/*`), archive.today, Google cache, Common Crawl. Deleted is rarely gone.
- **Corporate:** state Secretary of State business search (officers, registered agent, filings), OpenCorporates, SEC EDGAR (public companies, Form D, insider filings), UK Companies House, GLEIF LEI, state licensing boards, USPTO, D&B, Better Business Bureau, court dockets, UCC filings (state SOS), nonprofit Form 990 (ProPublica Nonprofit Explorer, Candid).
- **Courts:** PACER (federal civil/criminal/bankruptcy; RECAP mirror on CourtListener is free), state court portals by county, appellate opinions (CourtListener, Google Scholar), sex-offender registries, inmate locators (BOP, state DOC), liens and judgments (county recorder).
- **Property:** county assessor (ownership, value), county recorder/register of deeds (deeds, mortgages, liens; chain of title), GIS parcel viewers, FEMA flood maps, permits.
- **Professional:** state license lookups (bar, medical, nursing, contractor, real estate, CPA), NPI registry, FINRA BrokerCheck, SEC IAPD, FAA airman registry, FCC licenses.
- **Sanctions and watchlists:** OFAC SDN, OpenSanctions, World Bank debarment, Interpol notices, FBI wanted, state AG actions.
- **People and social:** public profiles only. Username pivot across platforms (same handle reused), profile photos reverse-searched (Google Lens, TinEye, Yandex, Bing Visual), EXIF where present, public posts for place/time anchors. Do not friend, follow, message or create fake accounts to see more.
- **Phone and email:** carrier/type lookup, breach-presence checks via HaveIBeenPwned-style services (presence only, never the leaked content), Gravatar, "forgot password" screens are off limits (that is pretexting).
- **Domains:** WHOIS and historical WHOIS, DNS history, certificate transparency (crt.sh), reverse IP, Google Analytics / AdSense ID pivots across sites.
- **Images and video:** reverse search, then geolocate from signage, architecture, sun angle, vegetation, license plate formats, utility poles, road markings. Cross-check with Street View and satellite imagery.
- **News:** Google News archive, Chronicling America, newspapers.com / GenealogyBank / NewspaperArchive (paywalled), local library newspaper databases (often free with a card), Nexis/Factiva if the user has access.

Capture discipline: for every page that matters, save the URL, the date and time retrieved, a full-page screenshot or PDF, and a hash of the file. Note the exact search string. A finding you cannot reproduce is not a finding.

### 4b. Public records requests

When a record exists but is not online, ask for it.
- Identify the custodian (agency, court clerk, county recorder, state archive, NARA unit).
- Use the right statute: federal FOIA (5 U.S.C. § 552) or the state public-records act; vital records and court files often have their own request forms and fees.
- Write the request narrowly: record type, name, date range, case or parcel number, format wanted, fee cap, and the statutory basis. Ask for the index or log if you cannot name the document.
- Track: date sent, response deadline (statutory), reference number, follow-up dates. Appeal denials in writing, citing the exemption claimed.
- Restricted records (adoption, juvenile, sealed, mental health, recent vitals) need standing. Say who can ask and how.

### 4c. Genealogy: records by question

Work from the known to the unknown, one generation at a time. Prove each link before stepping back. Do not jump to a famous same-surname ancestor and work forward.

| You want | First pull | Then |
|---|---|---|
| Birth date and parents | Birth certificate (where registration existed), baptism, delayed birth certificate, SS-5 application, family Bible | Census ages across decades, death certificate, obituary, tombstone, marriage application (parents' names from 1900s on), military and pension files |
| Marriage | County marriage license/register/return, church record, newspaper notice | Bonds and consents (pre-1850 South), divorce files, pension files (widow must prove the marriage), census "years married" (1900, 1910) |
| Death | Death certificate, cemetery record, obituary, probate | Church burial, coroner, SSDI (mostly 1962+), funeral home, veterans' headstone applications, mortality schedules (1850–1880) |
| Parents when no vitals exist | Probate (wills, administrations, guardianships, estate divisions), land (deeds naming heirs, "for love and affection" conveyances) | Tax lists (track a son's first appearance at 16–21), church, Bible, pension files, FAN club, DNA |
| Immigration and origin | Naturalization: declaration of intent + petition (after 27 Sep 1906 these name town of birth, ship and arrival date), passenger manifest, passport application | Church record in the old country via the town named; emigration records at the port of departure (Hamburg, Bremen lost); 1900–1930 census immigration/naturalization columns; alien registration (1940) and A-files |
| Military | Compiled service record, pension file (the richest family document in US archives), draft registration (WWI: men born 1872–1900; WWII: several registrations including the 1942 "old man's draft", born 1877–1897), bounty land | Unit histories, muster rolls, veterans' schedules (1840, 1890), headstone applications, state adjutant general reports, VA master index |
| Land | Deeds (grantor and grantee indexes), federal land patents (BLM GLO; public-land states), state land grants (state-land states: the original 13, VT, ME, KY, TN, WV, TX, HI), homestead case files (NARA) | Plat the tract (metes and bounds) to place neighbors; tax lists; road orders; processioning |
| Enslaved ancestors | 1870 census (first naming all formerly enslaved people), 1867 voter registrations, Freedmen's Bureau (1865–1872, labor contracts, marriages, rations, complaints), Freedman's Bank (1865–1874) | 1850/1860 slave schedules (enslaver's name, enslaved listed by age, sex, color only), enslaver's probate, deeds and bills of sale, plantation records, Southern Claims Commission, WPA narratives, church records, Civil War USCT pensions |
| Native American | Dawes Rolls and applications (1898–1914, Five Tribes), Guion Miller Roll (Eastern Cherokee, 1906–1909), Indian census rolls (1885–1940) | Agency records at NARA, allotment files, Eastern Cherokee claims; treat "Cherokee princess" family stories as a hypothesis to test, usually disproven |
| Jewish ancestry | JewishGen databases, Yad Vashem, JRI-Poland, Arolsen Archives, landsmanshaft and burial society records | Town (shtetl) pages, revision lists, Holocaust-era records, Soundex variants |

**US census by year, what it adds:** 1790–1840 head of household plus tallies (use tallies to test family composition). 1850 first names everyone free, with age, birthplace, occupation, value. 1860 adds personal estate. 1870 first names formerly enslaved people; parents foreign-born flag. 1880 relationships to head, parents' birthplaces, marital status, sickness. 1890 almost all destroyed (1921 fire); use the 1890 veterans schedule and state censuses. 1900 birth month and year, years married, children born / living, immigration year, naturalization status. 1910 same plus survivor of Union/Confederate forces. 1920 year naturalized, mother tongue. 1930 age at first marriage, veteran status and war, radio. 1940 residence in 1935, income, education; supplementary questions for two per page. 1950 released April 2022; 1960 due 2032. **State censuses** (notably NY 1855–1925, IA, KS, MN, WI, NJ, FL, SD) fill gaps.

**Vital registration start dates vary** (Massachusetts 1841 statewide; most states 1900–1920; some counties earlier; Georgia 1919; New Mexico 1920). Before then: church, Bible, probate, cemetery, newspaper, pension.

**Calendar trap:** Britain and its colonies moved from Julian to Gregorian in September 1752 and moved New Year from 25 March to 1 January. Dates between 1 January and 24 March before 1752 are written double-dated (e.g., 12 February 1731/32). Quaker records use numbered months; before 1752 the first month is March.

**Place trap:** county boundaries changed. A family that "moved" across five counties may never have left the farm. Check the Atlas of Historical County Boundaries (Newberry) for the county in force at the date of the record, and search the parent county for earlier records.

### 4d. International quick map

- **England and Wales:** civil registration from 1 July 1837 (GRO index; order certificates), censuses 1841–1921 (1921 released 2022), parish registers (FreeREG, county record offices, Ancestry/Findmypast), probate calendar 1858+, PCC wills before 1858 at TNA, nonconformist registers (TNA RG 4–8), poor law, manorial.
- **Scotland:** ScotlandsPeople (statutory registers 1855+, old parish registers, censuses 1841–1921, kirk sessions, wills). Scottish statutory records name both parents including the mother's maiden name on births, marriages and deaths.
- **Ireland:** civil registration 1864 (non-Catholic marriages 1845), free at irishgenealogy.ie; censuses 1901 and 1911 free (most earlier ones destroyed in the 1922 Four Courts fire); Griffith's Valuation 1847–1864 and Tithe Applotment 1823–1837 as census substitutes; Catholic parish registers (NLI, free images); PRONI for Ulster.
- **Canada:** Library and Archives Canada (censuses 1825–1931, passenger lists, CEF files), provincial vital records (BC, Ontario, Quebec on Ancestry/FamilySearch), Quebec Catholic registers (Drouin), land petitions.
- **Germany:** church books (Archion for Protestant, Matricula for Catholic), civil registration from 1874 (Prussia) / 1876 (Empire), Hamburg passenger lists 1850–1934, Ortsfamilienbücher, Meyers Gazetteer to place a town in its parish and civil district.
- **Italy:** Antenati (state archive civil records, 1809+ in the south, 1866+ nationwide), comune stato civile, parish books.
- **Scandinavia:** Norway Digitalarkivet (free), Sweden Riksarkivet (free) and ArkivDigital, Denmark Arkivalieronline (free); parish clerical surveys (husförhörslängder) track every household yearly.
- **Poland, Ukraine, Baltics:** Geneteka, Szukaj w Archiwach, metrical books via FamilySearch, JRI-Poland; expect changing borders and three languages (Polish, Russian, German, plus Latin).
- **Mexico and Latin America:** Catholic parish registers and civil registration on FamilySearch (large free image sets), padrones.
- **China, Japan, Korea:** jiapu/zupu clan genealogies, koseki (family registers, access restricted to descendants), hojeok; most work starts with living relatives and the hometown.

### 4e. DNA evidence

Tests: autosomal (atDNA; all lines, reliable to about 5th–6th cousins), Y-DNA (direct paternal line; surname studies; STR and Big Y SNP), mtDNA (direct maternal line; coarse), X-DNA (specific inheritance pattern useful for ruling lines out).

Approximate shared autosomal DNA (Shared cM Project v4, Bettinger; check the live tool at DNA Painter for the ranges and the probabilities):

| Relationship | Average cM | Typical range |
|---|---|---|
| Parent / child | 3485 | 2376–3720 |
| Full sibling | 2613 | 1613–3488 |
| Half sibling, grandparent, aunt/uncle | ~1750 | 1160–2460 |
| First cousin | 866 | 396–1397 |
| Great-grandparent / great-grandchild | 887 | 485–1486 |
| Half 1C, 1C1R | ~440 | 100–980 |
| Second cousin | 229 | 41–592 |
| 2C1R | 122 | 14–353 |
| Third cousin | 73 | 0–234 |
| Fourth cousin | 35 | 0–139 |

Method:
1. Confirm the known tree with close matches first (parents, siblings, known cousins). A missing expected match is a finding.
2. Cluster unknown matches (Leeds method: shared-match groups at 90–400 cM map roughly to the four grandparent lines; auto-clusters on MyHeritage/GEDmatch/DNAGedcom).
3. Build the matches' trees down from their common ancestors to find the intersection (descendancy research).
4. Test hypotheses with WATO (What Are The Odds, DNA Painter): place the subject at each candidate position and compare likelihoods.
5. Triangulate segments (three or more people sharing the same segment on the same chromosome, with a documented common ancestor) when the platform shows segments (23andMe, MyHeritage, FTDNA, GEDmatch; AncestryDNA does not).
6. Correct for endogamy (Ashkenazi, Acadian, Mennonite, island populations): shared cM overstates closeness; weight long segments and recent segments.
7. Ethnicity estimates are estimates. They are useful for continental-level questions and for confirming or questioning a grandparent line, not for naming a village or a tribe.
8. Write the DNA conclusion in the same proof argument as the documentary evidence. DNA alone proves biological relationship, not identity; documents alone prove identity, not biology. You need both.

### 4f. Library and archive research

Run a **reference interview** with yourself before searching: what is really being asked; what is already known; what form of answer is needed (fact, overview, exhaustive list, the original document); what date, place and language limits apply; what will count as done.

Search strategy:
- Start with a subject encyclopedia or a historiographical review to learn the vocabulary, the key names and the standard sources.
- Use controlled vocabulary (Library of Congress Subject Headings, MeSH) in catalogs; use keyword for full text. Find one good record, then harvest its subject headings and search those.
- Boolean, phrase, truncation (`wom?n`, `geneal*`), proximity (`NEAR/5`), field limits. Note each database's syntax.
- Citation chaining: backward through a good work's footnotes and bibliography; forward through Google Scholar "cited by", Web of Science, Scopus.
- Catalogs and unions: WorldCat (books anywhere; use it to find the nearest holding and request interlibrary loan), ArchiveGrid and NUCMC (manuscript collections), SNAC (people and the archives that hold their papers), DPLA, Europeana, Trove, HathiTrust and Internet Archive and Google Books (full text of pre-1929 works, and search-inside of later ones), Chronicling America (US newspapers to 1963), Library of Congress digital collections, NARA Catalog, state archive catalogs, university special collections finding aids (search "finding aid" + topic).
- Assume most archival material is not digitized. Read the finding aid at collection → series → box/folder → item level, then request scans or a lookup from the repository. Many will scan a folder for a fee; many have a reference desk that answers email.
- Grey literature: theses (ProQuest, OATD), government reports (GovInfo, HathiTrust US docs), trade and local publications, county histories (1870s–1920s "mug books": useful for leads, biased by paid subscription).
- Local resources: county historical and genealogical societies, local public library local-history rooms, church and diocesan archives, cemetery associations, funeral homes, fraternal lodges, school and college alumni offices, employer archives (railroads, mines, factories).

Archival principles to respect when citing and interpreting: provenance (who created and kept the records), original order (where an item sits says something about why it exists), and the difference between a record group, a series, a file unit and an item.

### 4g. Historical source criticism

For any document, before using it:
- **External:** Is it what it claims to be? Date, material, hand, printing, seal, archival chain, known forgeries of the type. Where did it come from and who has handled it?
- **Internal:** Who wrote it, for whom, why, how soon after the event, with what access and what interest? What would the author gain by shading it? What does it assume the reader knows?
- **Corroboration:** What independent sources agree or disagree? Independence means not derived from the same original.
- **Context:** Laws, customs, money, measures, calendars and vocabulary of the time and place. A "cousin" in 1700 may be any kin; "Mrs." was a status, not marital, before c.1800; "infant" meant a minor; "Junior" and "Senior" marked age within a community, not father and son.
- **Paleography:** learn the hand of the period (secretary hand, long s, thorn as "y" in "ye", abbreviation marks); transcribe literally, then normalize separately; mark uncertain readings in [square brackets].

## 5. Correlate: the three working instruments

Build these as files in the working directory and update them as you go.

1. **Research log** (`research-log.md`): one line per search. Date, repository or URL, record set, exact search terms or call number, result (including "nil"), citation, and what to do next. This is the deliverable that makes the work repeatable, and it stops you running the same empty search twice.
2. **Timeline** (`timeline.md` or a CSV): every dated event for the subject and the FAN club, with the source for each. Gaps and impossibilities jump out (a child born two years after the mother's death; a man in two states on the same census day).
3. **Evidence / identity table** (`evidence.csv`): rows of records, columns of identifying attributes, plus the grading columns from §2 and a column per hypothesis for the ACH marks.

For networks (business due diligence, criminal history, migration chains) add a **link chart**: nodes for people, companies, addresses, phones, accounts and events; edges labeled with the record that proves the link and its date. Graphviz or Mermaid is enough.

## 6. Resolve conflicts

Every conflict in the evidence gets one of these written resolutions:
- **Informant error:** the informant lacked knowledge (grade the information). Prefer the record closest in time to the event with the best-placed informant.
- **Clerical error:** transcription, index, enumerator; prove it by the original image or a parallel record.
- **Identity error:** two people have been merged; split the identity table and re-test.
- **Deliberate misstatement:** age shaved for a marriage or enlistment, origin changed for status, name changed to escape something. Look for motive and for the record where the truth leaked.
- **Genuine unknown:** state both readings and leave the question open. Do not average dates.

## 7. Write the conclusion

Use the **Genealogical Proof Standard** (BCG) as the bar for any identity or relationship conclusion, in genealogy or not:
1. Reasonably exhaustive research in the sources that could answer the question.
2. Complete and accurate citation of every source.
3. Analysis and correlation of the evidence.
4. Resolution of conflicting evidence.
5. A soundly reasoned, coherently written conclusion.

A conclusion that fails any element is a working hypothesis, labeled as such.

**Proof argument shape:** question → summary answer with confidence word → the evidence, item by item, each graded → how the items fit together (the timeline and the identity table do most of this) → the conflicts and how each was resolved → why the alternatives fail → what would overturn the conclusion.

**Confidence words, defined:**
- *Proven* – meets all five GPS elements; no unresolved conflict.
- *Probable* – strong indirect or single-source evidence; a named record could still overturn it.
- *Possible* – consistent but thin; one of several live hypotheses.
- *Disproven* – contradicted by reliable evidence.
- *Unknown* – searched, not found; list what was searched.

## 8. Cite so it can be found again

Follow *Evidence Explained* (Mills) style for records; a full reference note names the jurisdiction or creator, the record series, the specific volume/page/entry/certificate number, the repository and location, and (for images online) the website, URL and access date, plus the imaged source behind it. Example:

> 1880 U.S. census, Fayette County, Indiana, population schedule, Jennings Township, enumeration district 72, p. 12 (penned), dwelling 98, family 101, John Smith household; digital image, *FamilySearch* (https://www.familysearch.org : accessed 27 October 2026); citing NARA microfilm T9, roll 278.

For web pages and OSINT: author or site owner, title, URL, date published if shown, date and time accessed, and where the capture is stored. For records you requested: custodian, request reference, date received. For DNA: testing company, kit or match name as the user allows, shared cM and segments, date viewed.

Hand a finished bibliography in a prescribed academic style to `citation-literacy`.

## 9. Report format

```
# [Subject] — [Question]
**Prepared:** date · **Prepared for:** · **Purpose stated by client:** · **Scope and limits:**

## Answer
One paragraph. Confidence word first.

## What was established
Facts with footnote numbers. Nothing here without a citation.

## Evidence and analysis
The proof argument (§7). Tables where they beat prose.

## Conflicts and how they were resolved

## What was not found
Record sets searched with nil result, and why that matters.

## Open questions and next steps
Ranked by how much each would move the answer, with where to get it, cost and time.

## Sources
Full reference notes.

## Appendix
Research log · timeline · evidence table · link chart · captures.
```

Deliver as Markdown by default; a GEDCOM for trees when the user has a genealogy program; a CSV for the tables; PDFs of captures. Summarize for a non-specialist with `smart-brevity` if asked. Never bury a caveat in the appendix; the Answer paragraph carries it.

## 10. How to run it on this machine

- Fetch pages with `curl -sL` or Python `requests`; respect `robots.txt` and rate limits; identify as a research tool in the user agent. Save raw HTML or PDF beside the research log.
- Use the Wayback Machine CDX API (`http://web.archive.org/cdx/search/cdx?url=example.com/*&output=json`) to list captures, and `https://archive.org/wayback/available?url=...&timestamp=YYYYMMDD` to pick one.
- Public JSON endpoints that need no key: FamilySearch place and date authorities, Chronicling America (`/search/pages/results/?format=json`), OpenCorporates (rate limited), CourtListener REST API, SEC EDGAR full-text search (`efts.sec.gov/LATEST/search-index?q=`), OpenSanctions, BLM GLO patent search, Find a Grave (HTML only), Nominatim for geocoding.
- Paywalled sites (Ancestry, Newspapers.com, Findmypast, MyHeritage): only with the user's own account and only through the browser the user controls; do not script logins. Tell the user which record to open and what to look for.
- Bulk name-variant generation, Soundex, date-range math and census-age back-calculation belong in a short Python script, with the script saved so the log stays reproducible.
- Keep every working file in one case folder: `case-<slug>/` with `research-log.md`, `timeline.md`, `evidence.csv`, `captures/`, `sources/`, `report.md`.
- Never store a living person's identifiers in memory files, plugin skills or anywhere outside the case folder.

## 11. Fast checklists

**Lawful person locate (heir, witness, debtor, lost relative):** last known full name and variants → DOB or age → last address, employer, school → relatives and associates → voter rolls and property for current state → court and bankruptcy filings → obituaries of parents (list survivors and cities) → professional licenses → corporate officer filings → public social profiles → reverse image on known photos → archived pages → public-records request where legal. Stop and document the purpose check before the first step.

**Business due diligence:** legal name, entity number, jurisdiction, formation date, status, agent, officers → prior names and merged entities → UCC liens, judgments, tax liens → litigation in every state of operation plus federal → regulatory and licensing actions → sanctions and debarment → beneficial owners (where a register exists) → news and archived web → principal's personal litigation and other companies → site visit or imagery of the stated address → reconcile with what the party told the user; every mismatch is a finding.

**Brick wall:** restate the question (§1) → rebuild the identity table from original images, not indexes → list every record set for the time and place (use the FamilySearch Wiki county page and the state archive guide) and mark searched / not searched → FAN club of ten names → pull probate and land for the whole surname in the county → check neighboring and parent counties → check name variants with wildcards → newspapers for the county, not just the town → DNA clusters for the line → write up what you have and what would break it, then stop and ask for the next most valuable record rather than browsing.

**Provenance of a document or object:** physical description and photos → every mark, stamp, inscription, label → prior owners back to creation, each with a dated record (sale, auction, inventory, will, exhibition, loan) → gaps named and bounded → comparison with authenticated examples → expert consulted and their standing → stated confidence.

**Fact-check a claim:** state the claim exactly → find its first appearance → identify the original source behind it → check whether the original says what the claim says → find independent corroboration or contradiction → rate (true / mostly true / unsupported / false / misattributed) with the chain shown.

## 12. Pitfalls that sink good researchers

- Grabbing the first same-name match. Build the identity row first.
- Trusting a compiled tree, a county history, or a DAR application as proof. They are leads.
- Searching only online. Perhaps a tenth of relevant records are imaged; the rest sit in a courthouse basement or a county archive.
- Searching the wrong county because the boundary moved, or the wrong country because the border moved.
- Reading an index date as an event date (recording date vs deed date; registration vs birth).
- Treating absence from an index as absence from the record set.
- Letting the client's story steer the hypothesis. Write the story down as Hypothesis A and give it a competitor.
- Stopping at "probable" and reporting "proven".
- Losing the search trail. If it is not in the log, it did not happen.
- Forgetting that the subject's descendants are real people who will read the report.

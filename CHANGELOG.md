# Changelog

All notable changes to SERTOR_kV are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.1.1] — 2026-06-10

### Added — Cohort-based recommender (institutional edition)
- New independent tab "Casuística / Cohort" (ES + EN) that recommends fractionation schedules from the user's own confirmed case library (AI Library), with fully local, transparent aggregation (no external AI).
- Weighting by clinical similarity (histology, aggressive subtype/grade, anatomical location, prognostic factors, diameter, depth, age) with three fixed presets: Balanced, Histology-centric, Location-centric.
- Secondary modulation by outcome (complete response reinforces the schedule; local recurrence/exitus penalise it).
- Confidence badge (high/medium/low) from number of usable cases + concordance.
- When fewer than 5 affine cases exist, complements with the existing indexed-literature recommender, clearly distinguishing the source of each suggestion.
- Auditable list of supporting cases; one-click load of the recommended schedule into the planner.
- The literature-based planner and the radiobiological engine are unchanged.

### Note
- v1.1.1 is a separate edition built on top of v1.0.0. Version 1.0.0 (registered with the Spanish RGPI and submitted to JACMP) remains frozen and unchanged.

---

## [1.0.0] — 2026-05-12

### Initial public release coinciding with submission to JACMP

#### Added

- **Radiobiological engine** implementing the linear-quadratic (LQ) model with the Fowler time-correction term (Fowler 1989, 2010).
  - Calculation of BED, EQD2, tumour control probability (TCP) and skin late NTCP.
  - Default parameters: α/β = 10 Gy (tumour), 3 Gy (late skin), Tk = 21 d, Tp = 3 d, α = 0.35 Gy⁻¹.
  - TDF/NSD calculated but explicitly labelled as obsolete (Fowler 2010).
- **Indexed literature database** of 48 references (1985–2024), curated by manual systematic search of PubMed and Scopus.
- **Evidence-weighted recommender** with weights for local control rate, cohort size, recency, α/β consistency, anatomical site match and toxicity penalty.
- **GEC-ESTRO / ESMO compliance checks** as colour-coded badges:
  - EQD2 tumour ≥ 50 Gy (curative intent)
  - BED₃ late skin < 130 Gy
  - Periocular fraction size ≤ 4 Gy/fx + lead shield reminder
  - Cartilage-overlying site caveat (McPartlin 2014)
- **Optional dermatoscopic AI module** with multimodal LLM call (Anthropic Claude / OpenAI GPT-4o) via local Python proxy.
  - Few-shot learning over up to 10 most similar cases from the institution's local library.
  - Cosine similarity over clinical feature vectors.
- **Spanish and English editions** with adapted clinical terminology (NCCN, NMSC, BCC/SCC).
- **CSV import** with bulk upload of historical cases.
- **Verification** against published reference schedules: Cognetta 2012, Abbatucci 1989, Locke 2001, Chan 2007, Mendenhall 2007 — all BED₁₀ values reproduced within ±0%. TCP model re-derived from Prior et al. (2021).
- **Local-first architecture** — patient data never leave the user's device.
- **Compliance by design** with EU GDPR and Spain's LOPDGDD.
- **MIT License** open-source release.
- **Registration** in the Spanish General Registry of Intellectual Property (RGPI).

#### Documentation

- Comprehensive README with quick-start instructions.
- Architecture documentation (`docs/ARCHITECTURE.md`).
- Installation guide (`docs/INSTALL.md`).
- Clinical user guide (`docs/USER_GUIDE.md`).
- 20 fictitious test patients in importable CSV format (`examples/`).

---

## Planned for future releases

### [1.1.0] — Planned

- Retrospective validation report against the institutional NMSC cohort (~800 patients, ≥24 month follow-up).
- Improved Lyman-Kutcher-Burman parameterisation with site-specific TD₅₀ values.
- Additional indexed publications post-2024.

### [2.0.0] — Planned

- Companion brachytherapy edition (SERTOR_BT) — released as separate repository.
- Multi-centre validation through SEOR (Spanish Society of Radiation Oncology).
- Optional FHIR interoperability layer.

---

[1.0.0]: https://github.com/slozares/SERTOR_kV/releases/tag/v1.0.0

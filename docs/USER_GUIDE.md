# User Guide

This document describes the typical clinical workflow with SERTOR_kV. It is intended for clinicians and medical physicists who use the tool to plan kilovoltage radiotherapy for non-melanoma skin cancer.

---

## At a glance

The application has seven tabs in the top navigation bar:

| Tab | Purpose |
|---|---|
| **Planner** | Main interface — input clinical data, get a recommendation |
| **Esquemas** | Browse the 36 indexed fractionation schedules |
| **Literatura** | Browse the 48 indexed publications |
| **Historial** | Past cases registered in this browser |
| **Checklist** | Pre-treatment checklist |
| **Biblioteca IA** | Local case library used for few-shot learning |
| **Admin** | API key, language, data export, library management |

---

## Typical workflow for a new patient

### 1. Open the Planner tab

The left sidebar holds the clinical input fields. The central panel will show the radiobiological metrics, recommendation and literature traceability.

### 2. Enter clinical data

| Field | Notes |
|---|---|
| Histología | Dropdown of NMSC subtypes (CBC nodular / superficial / infiltrative / sclerosing; CEC G1/G2/G3; Bowen; lentigo maligno) |
| Subtipo histológico | Auto-fills based on the histology choice |
| Grado | G1 / G2 / G3 / GX |
| Cirugía previa | No (primary) / Yes (recurrent) / Adjuvant after surgery |
| Intención | Radical / Adjuvant / Palliative |
| Localización | Dropdown of 80+ anatomical sites organised by region |
| Diámetro | In cm (slider) |
| Profundidad | In mm |
| Edad | Years |
| Sexo | M / F |
| Morfología | Circular / Rectangular / Irregular flat / Irregular 3D / Linear / Multifocal / Cavitary |

### 3. (Optional) Upload a dermatoscopic image

Drag a dermatoscopic photograph onto the camera icon in the left sidebar. If the AI module is enabled, the application will send the image through the local Python proxy to the chosen LLM and return a structured suggestion (probable histology, margin status, aggressive subtype features, tentative dose).

The AI suggestion is presented strictly as a hypothesis to be confirmed by the responsible clinician.

### 4. Read the output

The central panel shows:

| Metric | Meaning |
|---|---|
| **BED** (tumour) | Biologically Effective Dose using α/β = 10 Gy |
| **EQD2** | Equivalent dose at 2 Gy/fraction |
| **TCP** | Estimated tumour control probability |
| **NTCP** | Skin late normal-tissue complication probability |

Below the metrics:

- **Recommendation principal**: the highest-scoring schedule, with its supporting reference, BED₁₀, BED₃, and reported local control rate.
- **Compliance bar**: colour-coded badges:
  - ✓ green: constraint satisfied
  - ⚠ amber: critical caveat (e.g. periocular fraction size, cartilage overlap)
  - ✗ red: constraint violated
- **Esquemas alternativos**: 5–7 alternative schedules in a clickable grid. Clicking any of them reloads its parameters into the input panel and re-runs the entire pipeline.
- **Evidencia ponderada**: visual bars showing the weight of each reference in the recommendation (RC %, recency, n).

### 5. Save to history

Click **Guardar en historial** to register the case. You can then add follow-up information (response, toxicity, cosmetic outcome, photos) at later visits.

### 6. (Optional) Add to the AI library

If the case has a confirmed histology and a representative dermatoscopic photograph, you can add it to the **Biblioteca IA**. Future analyses will use this case as a few-shot example, which improves the specificity of the AI module over time without requiring any re-training.

---

## Workflow for the AI library

The Biblioteca IA is the "memory" of your service. Cases added here are used as examples for new dermatoscopic analyses.

### Add a case manually

1. Go to **Biblioteca IA**.
2. Upload a confirmed dermatoscopic image.
3. Fill the fields (histology, location, morphology, outcome).
4. Click **GUARDAR EN BIBLIOTECA**.

### Bulk import from CSV

If you have a historical database of confirmed cases, you can import them in bulk:

1. Prepare a CSV with the following columns (semicolon-separated):
   ```
   AR;sexo;edad;histologia;localizacion;morfologia;grado;diam_mm;prof_mm;notas;outcome;filename;fecha;INTENCION;dosis_fx;dosis_total
   ```
2. (Optional) Prepare a folder with the dermatoscopic images named exactly as the `filename` column.
3. In **Biblioteca IA**:
   - Click **1. Cargar FOTOS** and select all images.
   - Click **2. Cargar CSV** and select the CSV file.
4. The application validates each row and adds the cases to the library.

A template CSV with 20 fictitious patients is included in `examples/20_test_patients.csv`.

### Configure few-shot learning

In **Biblioteca IA → Configuración few-shot**:

- **Casos a usar como ejemplo**: 0 (disabled), 3 (recommended), 5, or 10.
- **Selección de ejemplos**: Most recent / By histology match / By location match / Random.

The chosen examples are appended to every LLM call as previous user/assistant pairs.

---

## Workflow for outcome registration

Tracking outcomes is essential for the long-term value of the tool. After a patient completes treatment:

1. Go to **Historial** and find the case.
2. Click the eye icon (👁) to register the outcome.
3. Fill:
   - **Respuesta tumoral**: RC (complete response) / RP (partial) / NR (no response) / EP (progressive disease) / Exitus.
   - **Toxicidad aguda**: CTCAE v5.0 grade 0–4.
   - **Toxicidad tardía**: LENT-SOMA grade 0–4 (≥ 6 months post-treatment).
   - **Cosmética**: Excellent / Good / Fair / Poor.
   - **Satisfacción**: 1–5 stars.
4. (Optional) Add follow-up photographs (1m, 3m, 6m, 12m, recurrence).

Once 5 or more outcomes are registered, the recommender activates a **logit recalibration** (maximum ±0.4 adjustment) based on the local cohort's actual results. This is a small institutional adaptation that does not override the published literature but lets your local experience modulate the recommendation.

---

## Tips and best practices

- **Always verify the AI suggestion**. The dermatoscopic AI module is a hypothesis-generation aid, not a diagnostic tool. The treating clinician retains full responsibility.
- **Export the case library regularly**. The library is stored in the browser's `localStorage` and survives application updates, but is lost if the browser data is cleared or the device is changed. Export to CSV monthly as a backup.
- **Use the English edition for international patients**. The clinical strings have been reformulated (not literally translated) to use standard international terminology (NMSC, BCC/SCC, NCCN guidelines).
- **Clicking an alternative schedule** reloads its parameters into the calculator. Useful for what-if analyses ("how would the BED change if we went to 5 fractions?").
- **The Literatura tab** shows the underlying database. Every recommendation in the Planner can be traced back to specific rows in this tab.

---

## Common questions

**Q: Can I use SERTOR_kV for megavoltage (electron or photon) treatments?**
A: No. The radiobiological parameters and the indexed literature are calibrated for kilovoltage radiotherapy of NMSC. A companion brachytherapy edition (SERTOR_BT) covers ¹⁹²Ir HDR/PDR/LDR.

**Q: Is the recommendation legally binding?**
A: No. SERTOR_kV is a decision support tool. The treating clinician is fully responsible for the final treatment decision.

**Q: Do I need an internet connection?**
A: Only at startup (to load Chart.js from the CDN) and during AI image analyses (the local proxy reaches the LLM provider). All other functions work offline.

**Q: Can I integrate SERTOR_kV with my Treatment Planning System?**
A: There is no built-in integration. The output can be exported as CSV and copy-pasted into a TPS report.

**Q: How are patient identifiers handled?**
A: The `AR` field is a free-form text input. We recommend entering a pseudonymised identifier (your internal case number) and never the patient's name. The application does not validate the identifier format.

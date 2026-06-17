# Examples

This folder contains test data for verifying and exploring SERTOR_kV.

## `20_test_patients.csv`

A set of 20 fictitious patients representative of the typical NMSC clinical spectrum, ready to be imported into the Biblioteca IA.

**Format**: semicolon-separated CSV with UTF-8 BOM (compatible with Excel and the SERTOR_kV importer).

**Columns**:
```
AR ; sexo ; edad ; histologia ; localizacion ; morfologia ; grado ;
diam_mm ; prof_mm ; notas ; outcome ; filename ; fecha ;
INTENCION ; dosis_fx ; dosis_total
```

**Clinical coverage**:

| Subgroup | Count | Notes |
|---|---|---|
| CBC nodular | 8 | Various sizes and depths |
| CBC superficial | 3 | Including extended truncal lesion |
| CBC infiltrative / sclerosing | 4 | Includes one recurrence |
| CBC pigmented | 1 | |
| CEC G1 (well differentiated) | 2 | |
| CEC G2 (moderate) | 2 | |
| CEC G3 (poorly differentiated) | 1 | |
| CEC invasive | 2 | |
| Bowen (CEC in situ) | 1 | |
| Palliative case | 1 | 92-year-old patient |

**Anatomical sites**: nose (5 sub-sites), forehead, eyelid (periocular), ear, cheek, lip, temple, nasogenian fold, scalp, canthus.

**Schedules represented**: `24/8×3`, `44/4×11`, `54/3×18`, `60/3×20`, `50/2.5×20` periocular, `20/4×5` palliative.

**Outcomes**: 14 complete responses (RC), 3 partial responses (RP), 1 recurrence, 2 pending.

## How to import

1. Open SERTOR_kV in your browser.
2. Go to the **Biblioteca IA** tab.
3. Click **📄 2. Cargar CSV** in the bulk-import panel.
4. Select `20_test_patients.csv`.
5. The application will report `Imported 20 casos`.

## Privacy notice

All 20 patients are **completely fictitious**. The `AR` identifiers, dates, ages and clinical details are synthetic and do not correspond to any real patient. The data are intended only for demonstrating the application's import workflow and the look-and-feel of the Biblioteca IA.

Do not commit real patient data to this repository or to any public Git repository.

# Installation

## TL;DR

> Open `src/es/kv_rt_planner_v5.html` or `src/en/kv_rt_planner_v5_EN.html` in your browser. Done.

No installation, no compilation, no dependencies (apart from a browser). Read on for details and for the optional AI module.

---

## Core functionality (no AI)

The radiobiological engine, recommender, literature database and GEC-ESTRO compliance checks run entirely in the browser. **No installation is required**.

1. Download or clone this repository:
   ```bash
   git clone https://github.com/slozares/SERTOR_kV.git
   cd SERTOR_kV
   ```
   Or simply download the ZIP and extract it.

2. Open the application:
   - **Spanish**: double-click `src/es/kv_rt_planner_v5.html`
   - **English**: double-click `src/en/kv_rt_planner_v5_EN.html`

3. The browser opens immediately. You can start working with patients.

Supported browsers:

| Browser | Minimum version |
|---|---|
| Google Chrome | 90+ |
| Mozilla Firefox | 88+ |
| Microsoft Edge | 90+ |
| Apple Safari | 14+ |

Required hardware:
- ≥ 512 MB free RAM
- ≥ 5 MB free disk space
- Display ≥ 1280×720 (recommended 1920×1080)

---

## Optional AI image-analysis module

The dermatoscopic image-analysis module requires a Python proxy and an API key (Anthropic Claude or OpenAI GPT-4o).

### Step 1: Install Python

Required version: **Python 3.7 or later**.

- **Windows**: Download from [python.org](https://www.python.org/downloads/windows/). During installation, check "Add Python to PATH".
- **macOS**: Pre-installed (verify with `python3 --version`) or install via Homebrew: `brew install python`.
- **Linux**: Typically pre-installed. If not: `sudo apt install python3` (Debian/Ubuntu) or equivalent.

No additional Python packages are required. SERTOR_kV uses only the Python standard library.

### Step 2: Get an API key

You need a key from one of the following providers:

- **Anthropic Claude**: https://console.anthropic.com (create account → API keys → create key)
- **OpenAI GPT-4o**: https://platform.openai.com (create account → API keys → create key)

The API key is held only on your local machine. SERTOR_kV does not transmit it anywhere except to the chosen provider when you explicitly run an image analysis.

### Step 3: Start the local server

- **Windows**: double-click `scripts/INICIAR_SERTOR_kV.bat`. The launcher starts the server on port 8001 and opens the browser automatically.

- **macOS / Linux**: open a terminal in the project root and run:
  ```bash
  python3 src/server.py
  ```
  Then open `http://localhost:8001` (Spanish) or `http://localhost:8001/en/` (English) in your browser.

### Step 4: Enter the API key in the application

1. Open the application.
2. Click the **Admin** tab.
3. Paste your API key. It is stored in the browser's `localStorage` and never transmitted to any third party other than the chosen LLM provider.

### Step 5: Test the AI module

1. Go to the **Planner** tab.
2. Drag a dermatoscopic image onto the upload area in the left sidebar.
3. The application sends the image through the local Python proxy to the LLM and displays a structured suggestion.

---

## Verification

To verify that the installation works:

1. Open the application (any edition).
2. Set: histology `CB Nodular`, location `Nariz — dorso nasal`, diameter `2 cm`, depth `3 mm`, age `78`.
3. Click **Calcular**.
4. The application should recommend a short hypofractionated facial schedule (citing Abbatucci 1989) with BED₁₀ ≈ 60 Gy and EQD2 ≈ 50 Gy.

If the result is different, verify that no input field is empty and that the histology and location codes match the dropdown options.

You can also import the provided test data (`examples/20_test_patients.csv`) via **Biblioteca IA → 2. Cargar CSV** to populate the case library with 20 fictitious patients.

---

## Troubleshooting

### "The application opens but the charts are blank"

The application loads Chart.js from a CDN at startup. If your network blocks `cdnjs.cloudflare.com`, the charts will not render. Solutions:

1. Whitelist `cdnjs.cloudflare.com` in your firewall.
2. Or download `chart.umd.min.js` locally and replace the `<script src="...">` tag in the HTML.

### "The AI module returns an error"

1. Verify that the Python server is running (terminal should show "Listening on port 8001").
2. Verify that the API key is correctly entered in the Admin tab.
3. Verify that your machine can reach `api.anthropic.com` or `api.openai.com`.

### "The page is slow / freezes when I have many cases"

The browser's `localStorage` has a limit of approximately 5–10 MB depending on the browser. If you exceed it:

1. Export the case library to CSV (**Biblioteca IA → ↓ CSV**).
2. Clear the library (**Biblioteca IA → BORRAR TODO**).
3. Re-import only the cases needed for the current session.

### "I want to use it on a tablet"

The application works on tablets but the layout is optimised for desktop (≥ 1280 px width). Use the browser's zoom controls if needed.

---

## Uninstalling

There is nothing to uninstall:

1. Delete the application folder.
2. If you want to clear the case library too, open the application once more and use **Admin → BORRAR TODO**, or clear the browser's `localStorage` for the file's origin.

---

## Updating

To update to a new version:

1. Pull the latest code:
   ```bash
   git pull origin main
   ```
   Or download the new ZIP.

2. **Important**: the case library is preserved in the browser's `localStorage` and survives application updates. To migrate the library between browsers or machines, export it as CSV before updating.

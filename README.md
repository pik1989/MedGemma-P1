# MedGemma Triage Assistant

A Streamlit demo application that uses a local `medgemma2` model via Ollama to triage **Chest X-ray** and **12-Lead ECG** images into `EMERGENCY`, `URGENT`, or `ROUTINE` with a brief reason.

> **Disclaimer:** For triage support only, not a final medical diagnosis.

## Project Structure

- `app.py` — Streamlit UI for uploading images, displaying triage results, and logging/downloading `results.csv`.
- `medgemma.py` — Calls the local `medgemma2` model through Ollama.
- `sample_images/` — Sample Chest X-ray and ECG images for quick testing.
- `requirements.txt` — Python dependencies.

## Prerequisites

- Python 3.10+
- [Ollama](https://ollama.com/) installed and running locally with the `medgemma2` model available:
  ```bash
  ollama list
  ```

## Setup & Run

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

Upload an image from `sample_images/` (or your own `.jpg`, `.jpeg`, or `.png`), select the image type, and click **Run Triage**.

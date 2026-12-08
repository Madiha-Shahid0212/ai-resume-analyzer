# ai-resume-analyzer
A Streamlit app that extracts resume details from PDFs and generates an AI summary.

## Project structure

```
app.py             Streamlit app (PDF extraction and analysis not yet implemented)
requirements.txt
.env.example
```

## Setup (Windows PowerShell)

1. Create a virtual environment:
   ```powershell
   python -m venv .venv
   ```
2. Activate it:
   ```powershell
   .venv\Scripts\Activate.ps1
   ```
3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
4. Copy the example environment file:
   ```powershell
   Copy-Item .env.example .env
   ```

## Run the app

```powershell
.venv\Scripts\streamlit.exe run app.py
```

The app will open in your browser at `http://localhost:8501`.

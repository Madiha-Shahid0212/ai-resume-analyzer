# ai-resume-analyzer

A Streamlit app that extracts resume details from PDFs and generates an AI summary.

## What this is

A small assignment project. You upload a PDF resume and the app:

1. Extracts the raw text from the PDF.
2. Sends that text to an LLM (via Groq) to pull out structured information.
3. Displays the result in readable sections:
   - Candidate contact details (name, email, phone, location)
   - AI-generated summary
   - Technical skills
   - Professional skills
   - Work experience (job title, company, dates, responsibilities)
   - Education (qualification, institution, dates)

A collapsible "View structured data" section also shows the same result as raw JSON.

## Built with

- Python
- [Streamlit](https://streamlit.io/) — the web UI
- [pdfplumber](https://github.com/jsvine/pdfplumber) — PDF text extraction
- [Pydantic](https://docs.pydantic.dev/) — defines and validates the structured output shape
- [Groq](https://console.groq.com/) — LLM API used for the analysis, with JSON Schema structured outputs

## Project structure

```
app.py             Everything: Streamlit UI, PDF extraction, Pydantic models, Groq call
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
4. Copy the example environment file and add your own Groq API key:
   ```powershell
   Copy-Item .env.example .env
   ```
   Then open `.env` and replace `your-groq-api-key-here` with a real key from
   [console.groq.com/keys](https://console.groq.com/keys). `.env` is listed in
   `.gitignore` and is never read by anyone but your local app.

## Run the app

```powershell
.venv\Scripts\python.exe -m streamlit run app.py
```

(Use `python -m streamlit run app.py` instead of `streamlit run app.py` directly if
your system's Application Control / antivirus policy blocks running `streamlit.exe`
as a standalone executable.)

The app opens in your browser, normally at `http://localhost:8501`.

## How it works (processing flow)

1. You upload a PDF and click **Extract Text** — `pdfplumber` reads every page
   and joins the text into one string, kept only in the browser session
   (`st.session_state`), never written to disk.
2. You click **Analyze Resume** — the extracted text is sent to Groq with a
   system prompt instructing it to extract only facts stated in the resume
   (no invented names, dates, employers, or skills), separate personal
   projects from real jobs, keep technical vs. professional skills apart,
   and describe an in-progress degree as ongoing rather than completed.
3. Groq is asked to return JSON matching a schema built directly from the
   app's Pydantic models (`ResumeAnalysis`, `ContactDetails`,
   `WorkExperience`, `EducationEntry`).
4. The JSON response is parsed with `ResumeAnalysis.model_validate_json()`.
   If it doesn't match the expected shape, the app shows an error instead
   of displaying bad data.
5. The validated result is rendered into the readable sections described
   above, and cached in session state so that ordinary reruns (e.g.
   expanding a section) don't repeat the Groq API call. Uploading a new
   file clears the previous result.

## Limitations

- **No OCR.** Only PDFs with a real text layer are supported. Scanned
  images or photos of a resume will extract no text, and the app will say
  so instead of guessing.
- **PDF layout affects extraction quality.** Multi-column layouts, tables,
  or unusual fonts can cause `pdfplumber` to extract text in an order that
  doesn't match the visual layout, which can affect what the LLM sees.
- **LLM output needs human review.** The app validates that Groq's
  response has the *correct shape* (right fields, right types) — it does
  **not** verify that the content is factually accurate. Treat the
  summary and extracted fields as a draft to check against the original
  resume, not a guaranteed-correct result.

## Privacy / data handling

- The uploaded PDF is read in memory only — it is **never saved to disk**
  by this app.
- Once you click **Analyze Resume**, the extracted resume **text** (not the
  PDF file itself) is sent to Groq's API over the network for processing.
  If you're testing with a real resume, be aware it leaves your machine at
  that point.
- Your Groq API key lives only in your local `.env` file, which is
  git-ignored and never committed.

## Verification results (see note on scope)

Automated and mocked checks (no real API calls) confirmed:
- Normal text-based PDFs extract correctly; empty/scanned (no text layer)
  PDFs extract to an empty string and trigger the "no readable text" message;
  corrupted/unreadable PDFs raise a clear error instead of crashing.
- Missing API key, authentication failure, rate limit, and connection errors
  are each caught and shown as a clear message, not a crash.
- Malformed/invalid model output is rejected by Pydantic validation rather
  than displayed.
- A failed re-analysis clears the previous result instead of leaving a
  stale success on screen.
- Ordinary Streamlit reruns (e.g. toggling an expander) do not trigger a
  new Groq API call; only clicking "Analyze Resume" does.
- Uploading a different file clears the previous extracted text and
  analysis.

Live tests (one real Groq call each, using an already-configured API key)
confirmed the full extract → analyze → display pipeline works end-to-end
on both a minimal resume (missing most fields) and a more complete one.

This confirms the app behaves correctly and fails safely — it does **not**
confirm that the AI's extracted content is always factually correct for
every real-world resume layout.

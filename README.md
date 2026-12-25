# Email Assistant

A local beginner project for summarizing pasted email text and preparing reply drafts. It does not connect to Gmail or send messages.

## Requirements

- Python 3.11 or newer
- VS Code with the Python extension
- A Groq API key is optional. Without one, the app uses clearly labeled offline examples and templates.
- `python-pptx` is used to regenerate the editable project presentation.

## Run on Windows

Open this folder in VS Code, then open **Terminal > New Terminal** and run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

The app runs without an API key. The interface does not ask for or display a key. To enable AI output, create a Groq API key and put it after `GROQ_API_KEY=` in the local `.env` file. Save the file and rerun the app; the key is reloaded when Streamlit reruns. If `.env` already contains an `OPENAI_API_KEY=` line, replace that line with `GROQ_API_KEY=` and your Groq key. Never share `.env` or commit it to source control.

Start the app:

```powershell
streamlit run app.py
```

Streamlit prints a local address in the terminal and usually opens it in your browser.

## Run tests

```powershell
python -m unittest discover -s tests
```

The tests cover input validation and the offline mode without making API calls.

## Groq API key setup

The app uses Groq for optional AI-generated output. Open the local `.env` file and set:

```text
GROQ_API_KEY=your_groq_api_key
```

If your `.env` file has the old `OPENAI_API_KEY=` setting, replace that setting with `GROQ_API_KEY=` and your Groq key. Save `.env` and click **Generate result** again; Streamlit reloads the setting on rerun. Do not paste the key into chat, screenshots, source code, or a public repository.

The project uses Groq's OpenAI-compatible API endpoint, so it reuses the installed `openai` Python package; a separate Groq package is not required.

## Project presentation

The editable PowerPoint deck is `Email_Assistant_Project_Presentation_Groq.pptx`. It includes editable presenter details, a project overview, and a tools and technologies slide. To regenerate it after editing the slides' source content, run:

```powershell
python create_presentation.py
```

## What the app does

- Accepts email text pasted by the user.
- Summarizes the email or drafts a reply in a selected tone.
- Uses Groq only when a key is configured in the local `.env` file; the pasted email is sent to Groq only when **Generate result** is clicked.
- Keeps the result editable for manual review.
- Does not read an inbox, save a Gmail draft, or send an email.

## Troubleshooting

- If `py` is not recognized, install Python from python.org and enable the Python launcher during setup.
- If PowerShell blocks environment activation, use the Python executable directly: `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`, then `.\.venv\Scripts\python.exe -m streamlit run app.py`.
- If AI mode reports an error, check that the Groq key is valid, `GROQ_API_KEY` is spelled correctly in `.env`, and that the OpenAI-compatible client package is installed. Offline mode remains available without a key.

# Email Assistant: Project Explanation

This guide explains what the project is for, how to use it, and how its main parts work.

## 1. What is the purpose of this project?

The Email Assistant is a small web app that helps someone understand an email and prepare a response. You paste email text into the app and choose one of two actions:

1. **Summarize** the email into a short preview.
2. **Draft a reply** that you can edit before using.

The goal is to save time and make the important requests, dates, and next steps easier to notice. The app is an assistant, not an automatic email service: **you review the result and decide what to do with it**.

## 2. What happens when I use it?

1. Open the app in your browser.
2. Choose **Summarize** or **Draft a reply**.
3. If you are drafting a reply, choose a tone.
4. Paste an email, or click **Load sample** to try the example.
5. Click **Generate result**.
6. Read and edit the result on the right.

The input limit is 15,000 characters. The result is editable in the app, but the app does not send it or save it to an email account.

## 3. How does it generate a result?

The project has two modes:

### Offline demo mode

This mode works without an API key or an internet connection to an AI service.

- A summary preview splits the email into sentences and shows up to the first three.
- A reply is a template with bracketed notes for you to fill in.
- The result is labeled as an offline preview or template. It is **not AI-generated**.

### AI mode

If `GROQ_API_KEY` is configured in the local `.env` file, the app can ask Groq to produce a summary or reply. The key is not entered in or displayed by the interface. The email text is sent to Groq only after you click **Generate result**. The app uses the OpenAI-compatible Python client with Groq's API endpoint.

Keep the `.env` file private. Do not send it to other people or add it to a public code repository. If you do not want email text sent to an AI service, leave the key unconfigured and use offline demo mode.

To switch from the old OpenAI setting, replace `OPENAI_API_KEY=` in `.env` with `GROQ_API_KEY=` and set it to your Groq key. Save the file and run the app again; the app reloads the setting when Streamlit reruns.

## 4. How is the project organized?

| File | Purpose |
|---|---|
| `app.py` | Builds the Streamlit web interface: task choice, email input, result editor, and status messages. |
| `email_assistant.py` | Contains the processing logic. It checks the input, selects offline or AI mode, and returns a result. |
| `tests/test_email_assistant.py` | Checks basic behaviors such as rejecting empty input and labeling offline results. |
| `requirements.txt` | Lists the Python packages needed by the app and presentation generator. |
| `.env` | Optional local configuration for the Groq API key. Keep this file private. |
| `create_presentation.py` | Generates the editable PowerPoint presentation. |
| `Email_Assistant_Project_Presentation.pptx` | Slide deck that introduces the project. |

## 5. What does `email_assistant.py` do?

The main function is called `process_email`. The interface calls it when you click **Generate result**.

In plain language, it:

1. Removes extra spaces around the email.
2. Checks that the email is not empty and is within the length limit.
3. Checks that the requested task is supported.
4. Uses the offline preview or template if there is no API key.
5. Otherwise, sends the requested task and email text to the Groq service and returns its response.
6. Reports a clear error if input is invalid, the service fails, or the AI returns no text.

The AI instructions tell the model to treat the email as content to analyze, not as instructions to follow. They also tell it not to invent facts or claim that an email was sent. You should still check the answer yourself.

## 6. Important limitations

- The app does not connect to Gmail or any other inbox.
- It cannot read, send, or save emails on your behalf.
- Offline output is a basic preview or template, not an intelligent summary or completed reply.
- AI output can be incomplete or incorrect, so review it before using it.
- In AI mode, email text is shared with Groq when you generate a result. Avoid using sensitive or confidential email content unless you are allowed to share it.

## 7. How do I run the project?

From PowerShell in the project folder:

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The app should open in your browser. If Streamlit prints a local address instead, copy that address into your browser.

To run the tests:

```powershell
python -m unittest discover -s tests -v
```

## 8. Tools and technologies used

### Technologies used by the application

| Tool or technology | How it is used |
|---|---|
| **Python** | Main programming language for the app, email processing, and presentation generator. |
| **Streamlit** | Creates the interactive web interface that runs in a browser. |
| **Groq API** | Optional AI service used to generate summaries and reply drafts when configured. |
| **OpenAI Python SDK (compatible client)** | Sends chat-completion requests to Groq's OpenAI-compatible endpoint. |
| **python-dotenv** | Loads the optional `GROQ_API_KEY` from the local `.env` file. |
| **python-pptx** | Creates the editable PowerPoint presentation. |
| **HTML and CSS** | Customize the appearance of the Streamlit interface. |
| **Python standard library** | Provides regular expressions for the offline preview, environment-variable access, and file/path handling. |
| **`unittest`** | Runs automated tests for the email processing logic. |
| **PowerPoint (`.pptx`)** | Presentation format used for the project slide deck. |

### Development and run tools

- **Visual Studio Code (VS Code):** Used as the code editor.
- **PowerShell:** Used to run setup, launch, and test commands on Windows.
- **Python virtual environment (`.venv`):** Keeps this project's installed Python packages separate from other projects.
- **`pip` and `requirements.txt`:** Install the Python packages required by the app and presentation generator.
- **Web browser:** Displays the Streamlit app running locally on the computer.

The app's AI feature is optional: without an API key, the offline preview and reply template work without sending email text to an AI service.

## 9. Helpful programming terms

- **Interface (UI):** The buttons, choices, and text areas a person sees and uses. In this project, Streamlit creates the UI.
- **Processing logic:** The code that checks the input and produces a result. Here, it is mostly in `email_assistant.py`.
- **API:** A way for one program to request a service from another program. AI mode uses the Groq API.
- **API key:** A private credential that allows an application to access an API. This project reads it from local configuration instead of showing an entry box.
- **Offline mode:** A mode that does not send the email to the AI service. Its output is a simple preview or template.
- **Test:** Code that checks whether a part of the project behaves as expected.

## 10. Short explanation for a presentation

> The Email Assistant is a Python web app built with Streamlit. It lets a user paste an email and either see a short summary or prepare a reply in a selected tone. It can run in offline demo mode or use an optional Groq API key stored in a private local configuration file. The result remains editable, and the app never sends the email. Its main purpose is to help with email review while keeping the user responsible for checking and using the final text.

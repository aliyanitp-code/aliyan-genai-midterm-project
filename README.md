# AI Marketing Content Generator (Reusable Prompt Templates)

**Bano Qabil — Generative AI Midterm Project (Project #7)**  
**Student:** Aliyan (`aliyanitp-code`)  
**Instructor:** Sir Hasnain Shaikh

An interactive Streamlit web application that generates **Blog Posts**, **Social Media Captions**, and **Marketing Emails** in selectable **Brand Tones** using reusable **System Prompts**, **Few-Shot Examples**, and **Structured JSON Output** validated with Pydantic.

---

## Features

- **Multiple Content Formats:**
  - Blog Post
  - Social Media Caption
  - Marketing Email (with dedicated email subject line)
- **Selectable Brand Tones:**
  - Professional
  - Friendly / Casual
  - Bold / Persuasive
  - Witty
- **Prompt Engineering Architecture:**
  - Reusable dynamic **System Prompts** tailored to each format and tone
  - Format-specific **Few-Shot Examples** embedded in the message history
  - Built-in **Prompt & Few-Shot Inspector** inside the UI
- **Structured JSON Output:**
  - Enforced via JSON response format and validated with **Pydantic** (`schemas.py`)
  - Side-by-side **Readable Preview** and **Structured JSON** tabs
  - One-click **Download `.txt`** and **Download `.json`** buttons

---

## Project Structure

```text
aliyan-genai-midterm-project/
├── app.py              # Streamlit UI
├── generator.py        # Groq/OpenAI API client & structured JSON generation
├── prompts.py          # Reusable system prompt builder & few-shot examples
├── schemas.py          # Pydantic schema for structured JSON output
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variable template
├── .gitignore          # Protects .env and local artifacts
└── README.md           # Project documentation
```

---

## How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/aliyanitp-code/aliyan-genai-midterm-project.git
   cd aliyan-genai-midterm-project
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .venv\Scripts\Activate.ps1
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   Copy `.env.example` to `.env` and add your Groq (or OpenAI) API key:
   ```env
   OPENAI_API_KEY=your_api_key_here
   OPENAI_BASE_URL=https://api.groq.com/openai/v1
   MODEL_NAME=openai/gpt-oss-20b
   ```

5. **Launch the Streamlit app:**
   ```bash
   streamlit run app.py
   ```

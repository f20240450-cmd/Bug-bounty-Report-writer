# 🐛 Bug Bounty Report Writer

An AI-powered tool that converts plain English vulnerability descriptions into professional bug bounty reports — ready to submit on HackerOne, Bugcrowd, Intigriti, and more.

## 🚀 Features

- Describe a vulnerability in plain English
- Select severity, vulnerability type, and platform
- AI generates a complete, structured professional report
- Choose from multiple free AI models via OpenRouter
- Download as `.txt` or `.md`
- Clean hacker-themed dark UI
- 🌐 Multi-language support: **English, Hindi (हिंदी), Telugu (తెలుగు)**

## 🛠️ Tech Stack

- **Frontend & Backend:** [Streamlit](https://streamlit.io/)
- **AI:** [OpenRouter API](https://openrouter.ai/) (free models available)
- **Language:** Python 3.11+

## ⚙️ Setup & Run

### 1. Clone the repo
```bash
git clone <your-repo-url>
cd bug-bounty-writer
```

### 2. Create virtual environment
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the app
```bash
streamlit run app.py
```

### 5. Get your free API key
- Sign up at [openrouter.ai](https://openrouter.ai/keys)
- Paste the key in the sidebar when the app loads

## 🌐 Supported Languages

| Language | Script |
|---|---|
| English | Latin |
| Hindi | हिंदी |
| Telugu | తెలుగు |

## 🤖 Free AI Models Available

| Model | Provider |
|---|---|
| openrouter/free | Auto-picks best free model |
| deepseek/deepseek-r1-0528:free | DeepSeek |
| meta-llama/llama-3.3-70b-instruct:free | Meta |
| nvidia/llama-3.1-nemotron-ultra-253b-v1:free | NVIDIA |
| qwen/qwen3-235b-a22b:free | Qwen |

## 📋 Report Structure Generated

1. **Title** — Concise vulnerability title
2. **Summary** — Executive overview
3. **Severity & CVSS** — Rating with justification
4. **Vulnerability Details** — Technical explanation
5. **Steps to Reproduce** — Clear numbered steps
6. **Proof of Concept** — Example payload/request
7. **Impact** — Business & technical impact
8. **Affected Component** — URL/parameter/feature
9. **Recommended Fix** — Remediation advice
10. **References** — CWE, OWASP, CVE links

## 📁 Project Structure

```
bug-bounty-writer/
├── app.py                  # Main Streamlit application
├── requirements.txt        # Python dependencies
├── README.md               # This file
├── SPECKIT.md              # Hackathon SpecKit submission
├── sample_input.md         # Demo input for testing
├── .gitlab-ci.yml          # CI/CD pipeline
├── .gitignore
└── .streamlit/
    └── config.toml         # Dark theme config
```

## 👤 Author

Built for Hackathon 2 — Solo submission | Theme: Open

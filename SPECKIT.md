# SpecKit — Bug Bounty Report Writer

## 1. Problem Statement
Security researchers and ethical hackers spend significant time writing structured bug reports after finding vulnerabilities. The writing process is repetitive, time-consuming, and inconsistent — especially for beginners who may not know how to professionally communicate a finding to a bug bounty platform. Additionally, non-English speakers face an extra barrier when using security tools.

## 2. Solution
**Bug Bounty Report Writer** is an AI-powered web app that takes a plain English description of a vulnerability and instantly generates a professional, structured bug bounty report ready to submit on platforms like HackerOne, Bugcrowd, or Intigriti. The app supports English, Hindi, and Telugu — making it accessible to a wider audience.

## 3. Target Users
- Student security researchers and ethical hackers
- CTF players moving into real-world bug bounties
- Developers doing internal security audits
- Security professionals who want to speed up report writing
- Non-English speakers in India (Hindi & Telugu communities)

## 4. Core Features

| Feature | Description |
|---|---|
| Plain English Input | Describe the bug naturally, no formatting required |
| Severity Selector | Informational / Low / Medium / High / Critical |
| Vulnerability Type | Dropdown with 10+ common vuln categories |
| Platform Selector | HackerOne, Bugcrowd, Intigriti, etc. |
| AI Model Selector | Choose from multiple free OpenRouter models |
| AI Report Generation | Generates a 10-section professional report |
| Download Options | Export as `.txt` or `.md` |
| 🌐 Multi-language UI | English, Hindi (हिंदी), Telugu (తెలుగు) |

## 5. Report Structure Generated
1. Title
2. Summary
3. Severity & CVSS Justification
4. Vulnerability Details
5. Steps to Reproduce
6. Proof of Concept
7. Impact
8. Affected Component
9. Recommended Fix
10. References (CWE / OWASP / CVE)

## 6. Tech Stack

| Layer | Technology |
|---|---|
| UI & Server | Streamlit (Python) |
| AI Provider | OpenRouter API (free tier) |
| AI Models | DeepSeek R1, LLaMA 3.3 70B, NVIDIA Nemotron, Qwen3 |
| HTTP Client | Python requests library |
| Language | Python 3.11+ |
| i18n | Built-in language dictionary (English / Hindi / Telugu) |

## 7. Architecture

```
User Input (Streamlit UI — English / Hindi / Telugu)
        ↓
Input Fields: description, severity, type, URL, impact, steps
        ↓
Prompt Builder (app.py)
        ↓
OpenRouter API → Free AI Model (DeepSeek / LLaMA / NVIDIA / Qwen)
        ↓
Structured Report Output
        ↓
Display + Download (.txt / .md)
```

## 8. How to Run

```bash
# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

Get a free API key at: https://openrouter.ai/keys

## 9. Future Enhancements
- PDF export
- CVSS score calculator
- Auto-detect vulnerability type from description
- Report history saved locally
- Templates per platform format
- Attach screenshots to report
- More Indian languages (Tamil, Kannada, Malayalam)

## 10. Team
- Solo submission — 1 member team
- Hackathon 2 | Theme: Open

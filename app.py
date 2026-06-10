import streamlit as st
import requests
from datetime import datetime

st.set_page_config(
    page_title="Bug Bounty Report Writer",
    page_icon="🐛",
    layout="wide"
)

st.markdown("""
<style>
    .main { background-color: #0d1117; }
    .stApp { background-color: #0d1117; color: #e6edf3; }
    .report-box {
        background-color: #161b22;
        border: 1px solid #30363d;
        border-radius: 8px;
        padding: 20px;
        font-family: monospace;
        white-space: pre-wrap;
    }
    h1 { color: #58a6ff !important; }
    h2, h3 { color: #e6edf3 !important; }
    .stButton > button {
        background-color: #238636;
        color: white;
        border: none;
        border-radius: 6px;
        padding: 0.5rem 1.5rem;
        font-weight: bold;
    }
    .stButton > button:hover { background-color: #2ea043; }
</style>
""", unsafe_allow_html=True)

st.title("🐛 Bug Bounty Report Writer")
st.markdown("*Describe a vulnerability in plain English — get a professional report instantly.*")
st.divider()

with st.sidebar:
    st.header("⚙️ Configuration")
    api_key = st.text_input("OpenRouter API Key", type="password", placeholder="sk-or-v1-...")
    model = st.selectbox("AI Model", [
        "openrouter/free",
        "deepseek/deepseek-r1-0528:free",
        "meta-llama/llama-3.3-70b-instruct:free",
        "nvidia/llama-3.1-nemotron-ultra-253b-v1:free",
        "qwen/qwen3-235b-a22b:free",
    ])
    st.markdown("[🔑 Get free API key](https://openrouter.ai/keys)", unsafe_allow_html=True)
    st.caption("💡 Use `openrouter/free` to auto-pick the best available free model.")
    st.markdown("---")
    st.header("📋 Report Settings")
    platform = st.selectbox("Target Platform", ["HackerOne", "Bugcrowd", "Intigriti", "Open Bug Bounty", "Custom"])
    severity = st.select_slider(
        "Severity",
        options=["Informational", "Low", "Medium", "High", "Critical"],
        value="Medium"
    )
    vuln_type = st.selectbox("Vulnerability Type", [
        "SQL Injection",
        "XSS (Cross-Site Scripting)",
        "CSRF",
        "IDOR (Broken Access Control)",
        "Authentication Bypass",
        "Remote Code Execution",
        "Server-Side Request Forgery (SSRF)",
        "Sensitive Data Exposure",
        "Security Misconfiguration",
        "Other"
    ])
    st.markdown("---")
    st.info("💡 **Tip:** Be specific about the endpoint, parameter, or feature affected.")

col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.subheader("📝 Describe the Vulnerability")
    target_url = st.text_input("Target URL / Endpoint", placeholder="https://example.com/api/users")
    description = st.text_area(
        "Vulnerability Description",
        placeholder="Describe what you found. E.g:\n'The /api/user?id= parameter is vulnerable to SQL injection. By passing a single quote I get a database error exposing the MySQL version. I was able to dump the users table using UNION-based injection.'",
        height=180
    )
    impact = st.text_area(
        "What is the Impact?",
        placeholder="E.g: An attacker can dump the entire users database including passwords, emails and personal data.",
        height=100
    )
    steps = st.text_area(
        "Steps to Reproduce (optional)",
        placeholder="1. Go to ...\n2. Enter payload ...\n3. Observe ...",
        height=120
    )
    generate_btn = st.button("🚀 Generate Report", use_container_width=True)

with col2:
    st.subheader("📄 Generated Report")

    if generate_btn:
        if not api_key:
            st.error("⚠️ Please enter your OpenRouter API key in the sidebar.")
        elif not description:
            st.error("⚠️ Please describe the vulnerability.")
        else:
            with st.spinner("Generating professional report..."):
                try:
                    prompt = f"""You are an expert security researcher. Generate a professional bug bounty report based on the following details.

Vulnerability Details:
- Platform: {platform}
- Severity: {severity}
- Type: {vuln_type}
- Target URL: {target_url or 'Not specified'}
- Description: {description}
- Impact: {impact or 'Not specified'}
- Steps to Reproduce: {steps or 'Not specified'}

Generate a complete, professional bug bounty report with the following sections:
1. Title (concise, professional vulnerability title)
2. Summary (2-3 sentence executive summary)
3. Severity & CVSS (severity rating with brief justification)
4. Vulnerability Details (technical explanation)
5. Steps to Reproduce (numbered, clear steps)
6. Proof of Concept (example payload or request if applicable)
7. Impact (business and technical impact)
8. Affected Component (URL, parameter, or feature)
9. Recommended Fix (clear remediation advice)
10. References (relevant CWE, OWASP, CVE links)

Format it professionally. Be technical but clear."""

                    response = requests.post(
                        "https://openrouter.ai/api/v1/chat/completions",
                        headers={
                            "Authorization": f"Bearer {api_key}",
                            "Content-Type": "application/json",
                            "HTTP-Referer": "https://bug-bounty-writer.app",
                            "X-Title": "Bug Bounty Report Writer"
                        },
                        json={
                            "model": model,
                            "messages": [{"role": "user", "content": prompt}],
                            "max_tokens": 2000
                        }
                    )

                    data = response.json()

                    if "error" in data:
                        st.error(f"❌ API Error: {data['error']['message']}")
                        st.info("💡 Try switching to **openrouter/free** in the sidebar.")
                    else:
                        report_text = data["choices"][0]["message"]["content"]
                        st.session_state["report"] = report_text
                        st.session_state["generated"] = True

                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")

    if st.session_state.get("generated") and st.session_state.get("report"):
        report = st.session_state["report"]
        st.markdown(f'<div class="report-box">{report}</div>', unsafe_allow_html=True)
        st.markdown("---")
        dcol1, dcol2 = st.columns(2)
        with dcol1:
         st.download_button(
            label="⬇️ Download as .txt",
            data=report,
            file_name=f"bug_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain",
            use_container_width=True
        )
        with dcol2:
         report_md = f"# Bug Bounty Report\n\n**Platform:** {platform}  \n**Severity:** {severity}  \n**Type:** {vuln_type}  \n**Date:** {datetime.now().strftime('%Y-%m-%d')}\n\n---\n\n{report}"
         st.download_button(
            label="⬇️ Download as .md",
            data=report_md,
            file_name=f"bug_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md",
            mime="text/markdown",
            use_container_width=True
        )
    else:
     st.info("👈 Fill in the vulnerability details and click **Generate Report**")

st.divider()
st.markdown("<center><small>Bug Bounty Report Writer • Powered by OpenRouter AI</small></center>", unsafe_allow_html=True)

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

# ── Language strings ──────────────────────────────────────────────────────────
LANGS = {
    "English": {
        "title": "🐛 Bug Bounty Report Writer",
        "subtitle": "*Describe a vulnerability in plain English — get a professional report instantly.*",
        "config": "⚙️ Configuration",
        "api_label": "OpenRouter API Key",
        "model_label": "AI Model",
        "report_settings": "📋 Report Settings",
        "platform_label": "Target Platform",
        "severity_label": "Severity",
        "vuln_label": "Vulnerability Type",
        "tip": "💡 **Tip:** Be specific about the endpoint, parameter, or feature affected.",
        "describe": "📝 Describe the Vulnerability",
        "url_label": "Target URL / Endpoint",
        "url_placeholder": "https://example.com/api/users",
        "desc_label": "Vulnerability Description",
        "desc_placeholder": "Describe what you found...",
        "impact_label": "What is the Impact?",
        "impact_placeholder": "E.g: An attacker can dump the entire users database...",
        "steps_label": "Steps to Reproduce (optional)",
        "steps_placeholder": "1. Go to ...\n2. Enter payload ...\n3. Observe ...",
        "generate_btn": "🚀 Generate Report",
        "generated": "📄 Generated Report",
        "fill_info": "👈 Fill in the vulnerability details and click **Generate Report**",
        "download_txt": "⬇️ Download as .txt",
        "download_md": "⬇️ Download as .md",
        "footer": "Bug Bounty Report Writer • Powered by OpenRouter AI",
        "err_api": "⚠️ Please enter your OpenRouter API key in the sidebar.",
        "err_desc": "⚠️ Please describe the vulnerability.",
        "spinner": "Generating professional report...",
        "err_model": "💡 Try switching to **openrouter/free** in the sidebar.",
        "language_label": "🌐 Language",
    },
    "हिंदी (Hindi)": {
        "title": "🐛 बग बाउंटी रिपोर्ट राइटर",
        "subtitle": "*सरल भाषा में कमज़ोरी बताएं — तुरंत पेशेवर रिपोर्ट पाएं।*",
        "config": "⚙️ कॉन्फ़िगरेशन",
        "api_label": "OpenRouter API कुंजी",
        "model_label": "AI मॉडल",
        "report_settings": "📋 रिपोर्ट सेटिंग्स",
        "platform_label": "लक्ष्य प्लेटफ़ॉर्म",
        "severity_label": "गंभीरता",
        "vuln_label": "कमज़ोरी का प्रकार",
        "tip": "💡 **सुझाव:** endpoint, parameter या feature के बारे में स्पष्ट रहें।",
        "describe": "📝 कमज़ोरी का विवरण दें",
        "url_label": "लक्ष्य URL / Endpoint",
        "url_placeholder": "https://example.com/api/users",
        "desc_label": "कमज़ोरी का विवरण",
        "desc_placeholder": "आपने क्या पाया...",
        "impact_label": "प्रभाव क्या है?",
        "impact_placeholder": "उदाहरण: हमलावर पूरा डेटाबेस निकाल सकता है...",
        "steps_label": "पुनरुत्पादन के चरण (वैकल्पिक)",
        "steps_placeholder": "1. यहाँ जाएं ...\n2. payload डालें ...\n3. देखें ...",
        "generate_btn": "🚀 रिपोर्ट बनाएं",
        "generated": "📄 बनाई गई रिपोर्ट",
        "fill_info": "👈 विवरण भरें और **रिपोर्ट बनाएं** पर क्लिक करें",
        "download_txt": "⬇️ .txt में डाउनलोड करें",
        "download_md": "⬇️ .md में डाउनलोड करें",
        "footer": "बग बाउंटी रिपोर्ट राइटर • OpenRouter AI द्वारा संचालित",
        "err_api": "⚠️ कृपया sidebar में OpenRouter API कुंजी डालें।",
        "err_desc": "⚠️ कृपया कमज़ोरी का विवरण दें।",
        "spinner": "पेशेवर रिपोर्ट बनाई जा रही है...",
        "err_model": "💡 sidebar में **openrouter/free** चुनें।",
        "language_label": "🌐 भाषा",
    },
    "తెలుగు (Telugu)": {
        "title": "🐛 బగ్ బౌంటీ రిపోర్ట్ రైటర్",
        "subtitle": "*సాధారణ భాషలో దుర్బలత్వాన్ని వివరించండి — వెంటనే నిపుణమైన నివేదిక పొందండి.*",
        "config": "⚙️ కాన్ఫిగరేషన్",
        "api_label": "OpenRouter API కీ",
        "model_label": "AI మోడల్",
        "report_settings": "📋 రిపోర్ట్ సెట్టింగ్స్",
        "platform_label": "లక్ష్య ప్లాట్‌ఫారమ్",
        "severity_label": "తీవ్రత",
        "vuln_label": "దుర్బలత్వం రకం",
        "tip": "💡 **చిట్కా:** endpoint, parameter లేదా feature గురించి స్పష్టంగా చెప్పండి।",
        "describe": "📝 దుర్బలత్వాన్ని వివరించండి",
        "url_label": "లక్ష్య URL / Endpoint",
        "url_placeholder": "https://example.com/api/users",
        "desc_label": "దుర్బలత్వం వివరణ",
        "desc_placeholder": "మీరు ఏమి కనుగొన్నారో వివరించండి...",
        "impact_label": "ప్రభావం ఏమిటి?",
        "impact_placeholder": "ఉదా: దాడి చేసే వ్యక్తి మొత్తం డేటాబేస్ తీసుకోవచ్చు...",
        "steps_label": "పునరావృత చేయడానికి దశలు (ఐచ్ఛికం)",
        "steps_placeholder": "1. ఇక్కడికి వెళ్ళండి ...\n2. payload నమోదు చేయండి ...\n3. గమనించండి ...",
        "generate_btn": "🚀 రిపోర్ట్ రూపొందించండి",
        "generated": "📄 రూపొందించిన రిపోర్ట్",
        "fill_info": "👈 వివరాలు నమోదు చేసి **రిపోర్ట్ రూపొందించండి** క్లిక్ చేయండి",
        "download_txt": "⬇️ .txt గా డౌన్‌లోడ్ చేయండి",
        "download_md": "⬇️ .md గా డౌన్‌లోడ్ చేయండి",
        "footer": "బగ్ బౌంటీ రిపోర్ట్ రైటర్ • OpenRouter AI ద్వారా నడపబడుతోంది",
        "err_api": "⚠️ దయచేసి sidebar లో OpenRouter API కీ నమోదు చేయండి.",
        "err_desc": "⚠️ దయచేసి దుర్బలత్వాన్ని వివరించండి.",
        "spinner": "నిపుణమైన నివేదిక రూపొందిస్తోంది...",
        "err_model": "💡 sidebar లో **openrouter/free** ఎంచుకోండి.",
        "language_label": "🌐 భాష",
    }
}

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    lang_choice = st.selectbox("🌐 Language / भाषा / భాష", list(LANGS.keys()))
    t = LANGS[lang_choice]

    st.markdown("---")
    st.header(t["config"])
    api_key = st.text_input(t["api_label"], type="password", placeholder="sk-or-v1-...")
    model = st.selectbox(t["model_label"], [
        "openrouter/free",
        "deepseek/deepseek-r1-0528:free",
        "meta-llama/llama-3.3-70b-instruct:free",
        "nvidia/llama-3.1-nemotron-ultra-253b-v1:free",
        "qwen/qwen3-235b-a22b:free",
    ])
    st.markdown("[🔑 Get free API key](https://openrouter.ai/keys)", unsafe_allow_html=True)
    st.caption("💡 Use `openrouter/free` to auto-pick the best available free model.")
    st.markdown("---")
    st.header(t["report_settings"])
    platform = st.selectbox(t["platform_label"], ["HackerOne", "Bugcrowd", "Intigriti", "Open Bug Bounty", "Custom"])
    severity = st.select_slider(
        t["severity_label"],
        options=["Informational", "Low", "Medium", "High", "Critical"],
        value="Medium"
    )
    vuln_type = st.selectbox(t["vuln_label"], [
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
    st.info(t["tip"])

# ── Main UI ───────────────────────────────────────────────────────────────────
st.title(t["title"])
st.markdown(t["subtitle"])
st.divider()

col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.subheader(t["describe"])
    target_url = st.text_input(t["url_label"], placeholder=t["url_placeholder"])
    description = st.text_area(t["desc_label"], placeholder=t["desc_placeholder"], height=180)
    impact = st.text_area(t["impact_label"], placeholder=t["impact_placeholder"], height=100)
    steps = st.text_area(t["steps_label"], placeholder=t["steps_placeholder"], height=120)
    generate_btn = st.button(t["generate_btn"], use_container_width=True)

with col2:
    st.subheader(t["generated"])

    if generate_btn:
        if not api_key:
            st.error(t["err_api"])
        elif not description:
            st.error(t["err_desc"])
        else:
            with st.spinner(t["spinner"]):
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
                        st.info(t["err_model"])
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
                label=t["download_txt"],
                data=report,
                file_name=f"bug_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                mime="text/plain",
                use_container_width=True
            )
        with dcol2:
            report_md = f"# Bug Bounty Report\n\n**Platform:** {platform}  \n**Severity:** {severity}  \n**Type:** {vuln_type}  \n**Date:** {datetime.now().strftime('%Y-%m-%d')}\n\n---\n\n{report}"
            st.download_button(
                label=t["download_md"],
                data=report_md,
                file_name=f"bug_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md",
                mime="text/markdown",
                use_container_width=True
            )
    else:
        st.info(t["fill_info"])

st.divider()
st.markdown(f"<center><small>{t['footer']}</small></center>", unsafe_allow_html=True)

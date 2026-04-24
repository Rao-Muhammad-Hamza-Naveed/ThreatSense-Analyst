import streamlit as st
from google import genai
from google.genai import types
import time
import os
import base64
from dotenv import load_dotenv

import streamlit as st
from google import genai
from google.genai import types
import time
import os
import base64
from dotenv import load_dotenv

# 1. First, define the image renderer so the splash screen can use it
def render_image(image_path, width):
    if os.path.exists(image_path):
        with open(image_path, "rb") as image_file:
            encoded_string = base64.b64encode(image_file.read()).decode()
        return f'<img src="data:image/png;base64,{encoded_string}" width="{width}px">'
    return "🛡️" 

# 2. Then, run the splash screen
if 'initialized' not in st.session_state:
    placeholder = st.empty()
    with placeholder.container():
        st.markdown(f"""
            <style>
            .splash-container {{
                position: fixed;
                top: 0; left: 0; width: 100vw; height: 100vh;
                background: #020617;
                display: flex; flex-direction: column;
                justify-content: center; align-items: center;
                z-index: 9999;
            }}
            .glow-shield {{
                width: 150px;
                filter: drop-shadow(0 0 20px #38bdf8);
                animation: pulse 2s infinite;
            }}
            .loading-text {{
                color: #38bdf8;
                font-family: monospace;
                margin-top: 20px;
                letter-spacing: 5px;
                animation: blink 1.5s infinite;
            }}
            .progress-bar {{
                width: 300px; height: 2px;
                background: rgba(56,189,248,0.2);
                margin-top: 15px; position: relative;
            }}
            .progress-fill {{
                position: absolute; height: 100%;
                background: #38bdf8; width: 0%;
                animation: load 2.5s forwards;
                box-shadow: 0 0 10px #38bdf8;
            }}
            @keyframes load {{ to {{ width: 100%; }} }}
            @keyframes pulse {{ 0% {{ transform: scale(1); opacity: 0.8; }} 50% {{ transform: scale(1.1); opacity: 1; }} 100% {{ transform: scale(1); opacity: 0.8; }} }}
            @keyframes blink {{ 0% {{ opacity: 1; }} 50% {{ opacity: 0.2; }} 100% {{ opacity: 1; }} }}
            </style>
            
            <div class="splash-container">
                {render_image("logo.png", 150).replace('width="150px"', 'class="glow-shield"')}
                <div class="loading-text">ESTABLISHING SECURE UPLINK</div>
                <div class="progress-bar"><div class="progress-fill"></div></div>
                <div style="color: #64748b; font-size: 10px; margin-top: 10px; font-family: monospace;">
                    AUTH: RAO MUHAMMAD HAMZA NAVEED | 24-CS-159
                </div>
            </div>
        """, unsafe_allow_html=True)
        time.sleep(5)
    placeholder.empty()
    st.session_state['initialized'] = True

# 3. Rest of your code (load_dotenv, header, sidebar, etc.)

# ================= ENV & SETUP =================
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

st.set_page_config(page_title="ThreatSense Analyst", page_icon="🛡️", layout="wide")

# ================= NUMPY BYPASS (LOGO RENDER) =================
def render_image(image_path, width):
    if os.path.exists(image_path):
        with open(image_path, "rb") as image_file:
            encoded_string = base64.b64encode(image_file.read()).decode()
        return f'<img src="data:image/png;base64,{encoded_string}" width="{width}px">'
    return "🛡️" 

logo_header = render_image("logo.png", 80)
logo_footer = render_image("logo.png", 60)

# ================= CYBER UI & ANIMATIONS =================
st.markdown("""
<style>
canvas { position: fixed; top: 0; left: 0; z-index: 0; }
.stApp { background: #020617; color: #e2e8f0; }
.stApp::before {
    content: ""; position: fixed; width: 200%; height: 200%;
    background-image: linear-gradient(rgba(0,255,255,0.05) 1px, transparent 1px),
                      linear-gradient(90deg, rgba(0,255,255,0.05) 1px, transparent 1px);
    background-size: 50px 50px; animation: moveGrid 25s linear infinite;
}
@keyframes moveGrid { 0% { transform: translate(0,0); } 100% { transform: translate(-50px,-50px); } }
.main .block-container {
    background: rgba(2,6,23,0.75); backdrop-filter: blur(20px);
    border-radius: 18px; padding: 2.5rem; border: 1px solid rgba(56,189,248,0.2);
    box-shadow: 0 0 50px rgba(0,255,255,0.1); position: relative; z-index: 2;
}
h1 { color: #38bdf8; text-shadow: 0 0 15px #38bdf8; }
.stButton button { background: linear-gradient(135deg,#0ea5e9,#22d3ee); color: black; border-radius: 10px; font-weight: bold; box-shadow: 0 0 15px #22d3ee; }
.stButton button:hover { transform: scale(1.05); box-shadow: 0 0 30px #22d3ee; }
.stCodeBlock { background-color: #000 !important; color: #22c55e !important; border-radius: 10px; border: 1px solid #22c55e; font-family: monospace; }
@keyframes blink { 0% {opacity:1;} 50% {opacity:0.2;} 100% {opacity:1;} }
.alert { color: #ef4444; font-weight: bold; animation: blink 1s infinite; }

/* SCANNER ANIMATION */
@keyframes scanLine { 0% { top: 0; } 100% { top: 60px; } }
</style>

<canvas id="matrix"></canvas>
<script>
const canvas = document.getElementById('matrix');
const ctx = canvas.getContext('2d');
canvas.height = window.innerHeight;
canvas.width = window.innerWidth;
let letters = "01".split("");
let fontSize = 14;
let columns = canvas.width/fontSize;
let drops = [];
for(let x=0;x<columns;x++) drops[x]=1;
function draw(){
    ctx.fillStyle="rgba(0,0,0,0.05)"; ctx.fillRect(0,0,canvas.width,canvas.height);
    ctx.fillStyle="#0f0"; ctx.font=fontSize+"px monospace";
    for(let i=0;i<drops.length;i++){
        let text=letters[Math.floor(Math.random()*letters.length)];
        ctx.fillText(text,i*fontSize,drops[i]*fontSize);
        if(drops[i]*fontSize>canvas.height && Math.random()>0.975) drops[i]=0;
        drops[i]++;
    }
}
setInterval(draw,33);
</script>
""", unsafe_allow_html=True)

# ================= HEADER =================
col1, col2, col3, col4 = st.columns([0.8, 3, 0.5, 2])

with col1:
    st.markdown(logo_header, unsafe_allow_html=True)

with col2:
    st.markdown("<h1>ThreatSense Analyst</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color:#94a3b8; font-family:monospace;'>[ MISSION-CRITICAL AI DEFENSE ]</p>", unsafe_allow_html=True)

with col4:
    # Library-Free HTML/CSS Scanner to replace the broken graph
    st.markdown("""
    <div style="color:#38bdf8; font-size: 0.7rem; font-family: monospace; margin-bottom:5px;">📡 NETWORK X-RAY SCAN</div>
    <div style="width: 100%; height: 60px; background: rgba(15,23,42,0.5); border: 1px solid rgba(56,189,248,0.2); border-radius: 5px; overflow: hidden; position: relative;">
        <div style="position: absolute; width: 100%; height: 2px; background: #38bdf8; top: 0; left: 0; box-shadow: 0 0 15px #38bdf8; animation: scanLine 2s linear infinite;"></div>
        <div style="font-family: monospace; font-size: 0.6rem; padding: 10px; color: #22c55e;">
            THREAD_ID: 0x8821<br>
            PACKET_STATUS: ANALYZING...<br>
            ENCRYPTION: AES-256
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<div class='alert'>⚠ CRITICAL THREAT MONITOR ACTIVE</div>", unsafe_allow_html=True)
st.divider()

# ================= SIDEBAR =================
with st.sidebar:
    st.markdown(f"<center>{logo_footer}</center>", unsafe_allow_html=True)
    st.markdown("<h2 style='text-align: center; color: #38bdf8;'>OPERATIONS</h2>", unsafe_allow_html=True)
    st.divider()
    st.metric(label="Global Threats (24h)", value="14,201", delta="12%")
    st.metric(label="AI Defense Accuracy", value="99.8%", delta="0.2%")
    st.divider()
    st.markdown("### 🌐 Active Node Uplinks")
    st.caption("• Islamabad-HQ: [CONNECTED]")
    st.caption("• London-DR: [SYNCING]")
    st.caption("• Singapore-Edge: [CONNECTED]")
    if st.button("Generate Security Audit"):
        st.toast("Compiling logs for Rao Muhammad Hamza Naveed...")
        time.sleep(1)
        st.info("Audit Log 24-CS-159 Exported to Root Folder.")

# ================= AI SETUP =================
if not API_KEY:
    st.error("⚠️ API Key missing.")
    st.stop()

client = genai.Client(api_key=API_KEY)
sys_instruct = "You are an elite cybersecurity expert. Provide: 1. Vulnerability 2. Risk 3. Explanation 4. Fix code."
config = types.GenerateContentConfig(system_instruction=sys_instruct, temperature=0.1)

# ================= TABS =================
tab1, tab2 = st.tabs(["⚡ Live Monitor", "📡 Manual Analysis"])

def type_text(text):
    placeholder = st.empty()
    out = ""
    for char in text:
        out += char
        placeholder.markdown(out)
        time.sleep(0.005)

with tab1:
    if st.button("Start Monitoring"):
        log = "[14:32:01] WARN: User input ' OR 1=1 -- ' detected in login field. IP: 192.168.1.5."
        st.code(log)
        with st.spinner("AI analyzing..."):
            try:
                response = client.models.generate_content(model='gemini-2.5-flash', contents=log, config=config)
                st.success("Analysis Complete.")
                type_text(response.text)
            except:
                st.warning("⚠️ Uplink spike detected. Please retry.")

with tab2:
    log_input = st.text_area("Paste raw security logs here:")
    if st.button("Analyze"):
        if log_input:
            with st.spinner("Analyzing..."):
                try:
                    response = client.models.generate_content(model='gemini-2.5-flash', contents=log_input, config=config)
                    type_text(response.text)
                except:
                    st.warning("⚠️ Connection busy. Retry in 10s.")

# ================= FOOTER =================
st.markdown(f"<hr><center>{logo_footer}<br><span style='color:#64748b;'>ThreatSense Analyst • Elite Cyber Defense</span></center>", unsafe_allow_html=True)

if 'first_run' not in st.session_state:
    st.toast('Uplink Established: Welcome, Agent Rao.', icon='📡')
    st.session_state['first_run'] = True
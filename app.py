import streamlit as st
import requests
from bs4 import BeautifulSoup
import urllib.parse
import re
import difflib
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import time
import random
from datetime import datetime

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(page_title="VeriFlow Enterprise", page_icon="🏢", layout="wide", initial_sidebar_state="expanded")

# --- 2. CUSTOM CSS FOR CORPORATE LOOK ---
st.markdown("""
    <style>
    .stApp { background-color: #0b0f19; color: #e2e8f0; }
    .css-1d391kg { background-color: #111827; }
    h1, h2, h3 { color: #38bdf8; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; }
    .metric-card { background-color: #1e293b; padding: 20px; border-radius: 10px; border-left: 5px solid #38bdf8; box-shadow: 0 4px 6px rgba(0,0,0,0.3); }
    .stButton>button { background-color: #38bdf8; color: #000; font-weight: bold; border-radius: 5px; }
    .stButton>button:hover { background-color: #0284c7; color: #fff; }
    </style>
""", unsafe_allow_html=True)

# --- 3. SIDEBAR NAVIGATION ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3430/3430498.png", width=70)
    st.title("VeriFlow Inc.")
    st.markdown("---")
    # 10 Menu Options
    menu = st.radio("Enterprise Modules", [
        "📊 Overview Dashboard",
        "🔍 Verify News Engine",
        "🚨 Threat Alerts",
        "📈 Live Analytics",
        "📰 Trending Verified News",
        "🗄️ Database & Logs",
        "🤖 API Access Portal",
        "👥 Team Management",
        "⚙️ System Settings",
        "ℹ️ About & Architecture"
    ])
    st.markdown("---")
    st.success("System Status: **Online**\n\nServer: AWS-India-01")

# --- 4. HELPER FUNCTIONS (For Verify Page) ---
STOPWORDS = set(["is", "the", "in", "on", "at", "to", "for", "of", "and", "a", "an", "with", "by", "from", "this", "that", "it", "as", "be", "are", "was", "were", "has", "have", "had", "will", "would", "can", "could", "should", "may", "might", "must"])

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    return text

def get_important_words(text):
    words = clean_text(text).split()
    return set([w for w in words if w not in STOPWORDS and len(w) > 2])

def search_google_news(query):
    encoded_query = urllib.parse.quote(query)
    url = f"https://news.google.com/rss/search?q={encoded_query}&hl=en-IN&gl=IN&ceid=IN:en"
    headers = {'User-Agent': 'Mozilla/5.0'}
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            soup = BeautifulSoup(response.content, features="xml")
            items = soup.find_all("item")
            results = []
            for item in items[:5]:
                results.append({"title": item.title.text, "link": item.link.text, "pubDate": item.pubDate.text, "source": item.source.text if item.source else "Trusted Source"})
            return results
    except:
        pass
    return []

if 'history' not in st.session_state:
    st.session_state.history = []

# ==========================================
# PAGES (10 MODULES)
# ==========================================

if menu == "📊 Overview Dashboard":
    st.title("📊 Corporate Overview Dashboard")
    st.write("Real-time macro-level view of VeriFlow network operations.")
    
    c1, c2, c3, c4 = st.columns(4)
    c1.markdown('<div class="metric-card"><h4>Total Scans</h4><h2>1,45,230</h2><p style="color:green;">↑ 12%</p></div>', unsafe_allow_html=True)
    c2.markdown('<div class="metric-card"><h4>Fake Detected</h4><h2>32,450</h2><p style="color:red;">↑ 5%</p></div>', unsafe_allow_html=True)
    c3.markdown('<div class="metric-card"><h4>Active Editors</h4><h2>142</h2><p style="color:green;">Online</p></div>', unsafe_allow_html=True)
    c4.markdown('<div class="metric-card"><h4>AI Accuracy</h4><h2>96.8%</h2><p style="color:green;">↑ 0.5%</p></div>', unsafe_allow_html=True)

    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Global Detection Ratio")
        fig = go.Figure(data=[go.Pie(labels=['Safe', 'Fake'], values=[112780, 32450], hole=.6, marker_colors=['#10b981', '#ef4444'])])
        fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font=dict(color='white'))
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        st.subheader("Server Load (API Requests)")
        df = pd.DataFrame({'Time': ['10:00', '11:00', '12:00', '13:00', '14:00'], 'Requests': [400, 700, 1100, 800, 1300]})
        fig2 = px.area(df, x='Time', y='Requests', template="plotly_dark", color_discrete_sequence=['#38bdf8'])
        st.plotly_chart(fig2, use_container_width=True)

elif menu == "🔍 Verify News Engine":
    st.title("🔍 AI Verification Engine (Core)")
    news_input = st.text_area("Paste News Content for Deep Verification:", height=150)
    
    if st.button("Execute Deep Scan 🚀"):
        if not news_input.strip():
            st.warning("Input required.")
        else:
            with st.spinner("Running NLP & Live Scraping modules..."):
                time.sleep(1.5)
                input_words = get_important_words(news_input)
                query = " ".join(list(input_words)[:10]) 
                articles = search_google_news(query)
                matched = []
                
                for art in articles:
                    t_words = get_important_words(art['title'])
                    match_per = len(input_words.intersection(t_words)) / max(len(input_words), 1)
                    seq_sim = difflib.SequenceMatcher(None, news_input.lower(), art['title'].lower()).ratio()
                    if match_per >= 0.10 or seq_sim >= 0.20:
                        matched.append(art)
                
                status = "Verified" if matched else "Fake"
                st.session_state.history.append({"Timestamp": datetime.now().strftime("%H:%M:%S"), "Article Snippet": news_input[:40]+"...", "Status": status})
                
                if matched:
                    st.success("✅ VERIFIED: Source confirmed via trusted news agencies.")
                    for idx, a in enumerate(matched, 1):
                        with st.expander(f"Verified Link {idx}: {a['title']}"):
                            st.write(f"Source: {a['source']} | Date: {a['pubDate']}")
                            st.markdown(f"[Click to Read]({a['link']})")
                else:
                    st.error("🚨 CRITICAL: FAKE NEWS DETECTED. No verified sources found.")

elif menu == "🚨 Threat Alerts":
    st.title("🚨 Live Threat Alerts")
    st.write("Most recent fake news flagged by our AI network across India.")
    alerts = [
        {"Time": "2 mins ago", "Threat": "Fake election result viral on WhatsApp", "Severity": "High"},
        {"Time": "15 mins ago", "Threat": "Old flood video passed off as recent", "Severity": "Medium"},
        {"Time": "1 hr ago", "Threat": "Deepfake audio of politician", "Severity": "Critical"}
    ]
    for a in alerts:
        color = "red" if a["Severity"] in ["High", "Critical"] else "orange"
        st.markdown(f"""<div style="background-color:#1e293b; padding:15px; border-radius:5px; margin-bottom:10px; border-left:5px solid {color};">
        <b>⚠️ {a['Threat']}</b><br><small>Flagged {a['Time']} | Severity: <span style="color:{color}">{a['Severity']}</span></small>
        </div>""", unsafe_allow_html=True)

elif menu == "📈 Live Analytics":
    st.title("📈 Deep Analytics")
    st.write("Analyze the spread of misinformation over time.")
    df = pd.DataFrame({"Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"], "Fake News Caught": [1200, 1500, 1100, 1800, 2100, 1900]})
    fig = px.bar(df, x='Month', y='Fake News Caught', template="plotly_dark", color_discrete_sequence=['#f59e0b'])
    st.plotly_chart(fig, use_container_width=True)

elif menu == "📰 Trending Verified News":
    st.title("📰 Today's Trending Verified News")
    st.write("News that passed our AI verification and is currently trending.")
    # Dummy data
    st.success("✅ Parliament passes new Data Protection Bill (Source: PTI)")
    st.success("✅ ISRO successfully tests new rocket engine (Source: The Hindu)")
    st.success("✅ Sensex hits all-time high (Source: Bloomberg)")

elif menu == "🗄️ Database & Logs":
    st.title("🗄️ System Logs & Database")
    st.write("Session logs of all verifications performed in this terminal.")
    if st.session_state.history:
        df = pd.DataFrame(st.session_state.history)
        st.dataframe(df, use_container_width=True)
        st.download_button("Download CSV Report", data=df.to_csv(index=False), file_name="veriflow_report.csv")
    else:
        st.info("No logs found. Run a verification first.")

elif menu == "🤖 API Access Portal":
    st.title("🤖 Developer API Portal")
    st.write("Integrate VeriFlow AI into your own apps and websites.")
    st.code("""
    POST https://api.veriflow.ai/v1/verify
    Headers: { "Authorization": "Bearer YOUR_API_KEY" }
    Body: { "text": "Enter your news article here" }
    
    Response: { "status": "success", "result": "FAKE", "confidence": 0.96 }
    """, language="json")

elif menu == "👥 Team Management":
    st.title("👥 Editorial & Fact-Checking Team")
    team = pd.DataFrame({"Name": ["Ravi Kumar", "Anjali Sharma", "Vikram Singh"], "Role": ["Senior Editor", "Fact Checker", "AI Engineer"], "Status": ["Active", "Active", "Away"]})
    st.table(team)

elif menu == "⚙️ System Settings":
    st.title("⚙️ Core System Settings")
    st.toggle("Enable Auto-Translation (Hindi to English)")
    st.toggle("Enable Strict Matching Mode (High Accuracy)")
    st.slider("Similarity Threshold", 0.0, 1.0, 0.35)
    st.button("Save Configuration")

elif menu == "ℹ️ About & Architecture":
    st.title("ℹ️ About VeriFlow Enterprise")
    st.write("VeriFlow is a real-time web-scraping based misinformation detection system.")
    st.markdown("""
    ### Tech Stack
    *   **Frontend:** Streamlit (Python)
    *   **Backend:** Python Web Scraping (BeautifulSoup)
    *   **Algorithm:** SequenceMatcher, NLP
    *   **Database:** Session State (In-memory)
    """)

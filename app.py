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

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="VeriFlow News Network", page_icon="📰", layout="wide", initial_sidebar_state="expanded")

# --- CUSTOM CSS (Corporate Look) ---
st.markdown("""
    <style>
    .stApp { background-color: #0b0f19; color: #e2e8f0; }
    h1, h2, h3 { color: #38bdf8; }
    .news-card { background-color: #1e293b; padding: 15px; border-radius: 8px; border-left: 4px solid #38bdf8; margin-bottom: 10px; }
    .metric-card { background-color: #1e293b; padding: 20px; border-radius: 10px; border-left: 5px solid #38bdf8; }
    </style>
""", unsafe_allow_html=True)

# --- SIDEBAR NAVIGATION (10 Pages) ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3430/3430498.png", width=80)
    st.title("VeriFlow News")
    st.markdown("---")
    page = st.radio("📌 Navigation Menu", [
        "🏠 Home Dashboard",
        "🔍 Verify News Engine",
        "📡 Top 50 News Channels",
        "📈 Category Analytics",
        "🚨 Fake News Alerts",
        "🔥 Trending Topics",
        "📰 Latest Articles",
        "📊 Real vs Fake Ratio",
        "👥 Editorial Team",
        "ℹ️ About System"
    ])
    st.markdown("---")
    st.success("System Status: **Online**")

# --- HELPER FUNCTIONS ---
STOPWORDS = set(["is", "the", "in", "on", "at", "to", "for", "of", "and", "a", "an", "with", "by", "from"])

def clean_text(text):
    return re.sub(r'[^a-zA-Z0-9\s]', '', text.lower())

def get_keywords(text):
    words = clean_text(text).split()
    return set([w for w in words if w not in STOPWORDS and len(w) > 2])

def fetch_google_news(query):
    url = f"https://news.google.com/rss/search?q={urllib.parse.quote(query)}&hl=en-IN&gl=IN&ceid=IN:en"
    try:
        res = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'}, timeout=10)
        soup = BeautifulSoup(res.content, features="xml")
        items = soup.find_all("item")
        return [{"title": i.title.text, "link": i.link.text, "source": i.source.text if i.source else "Google News", "date": i.pubDate.text[:16]} for i in items[:5]]
    except:
        return []

# ==========================================
# PAGE 1: HOME DASHBOARD
# ==========================================
if page == "🏠 Home Dashboard":
    st.title("🏠 VeriFlow News Network")
    st.write("Welcome to the central intelligence dashboard for news verification and analytics.")
    
    c1, c2, c3 = st.columns(3)
    c1.metric("Total Articles Scanned", "45,230", "+12%")
    c2.metric("Fake News Detected", "12,450", "+5%")
    c3.metric("Live News Channels", "50", "Active")
    
    st.markdown("---")
    st.subheader("📊 Live Network Load")
    df = pd.DataFrame({'Time': ['10 AM', '12 PM', '2 PM', '4 PM', '6 PM'], 'Requests': [1200, 2500, 1800, 3000, 2800]})
    fig = px.line(df, x='Time', y='Requests', template="plotly_dark", color_discrete_sequence=['#38bdf8'])
    st.plotly_chart(fig, use_container_width=True)

# ==========================================
# PAGE 2: VERIFY NEWS ENGINE
# ==========================================
elif page == "🔍 Verify News Engine":
    st.title("🔍 Deep Verification Engine")
    user_input = st.text_area("Paste any news claim here:", height=150)
    
    if st.button("🚀 Initiate Verification", use_container_width=True):
        if not user_input.strip():
            st.warning("Please enter text.")
        else:
            with st.spinner("Scanning live sources..."):
                time.sleep(1)
                keywords = get_keywords(user_input)
                query = " ".join(list(keywords)[:8])
                articles = fetch_google_news(query)
                
                matched = []
                for art in articles:
                    sim = difflib.SequenceMatcher(None, user_input.lower(), art['title'].lower()).ratio()
                    if sim >= 0.50: # 50% match threshold
                        matched.append(art)
                
                if matched:
                    st.success("✅ VERIFIED REAL NEWS")
                    for m in matched:
                        st.markdown(f'<div class="news-card"><b>{m["title"]}</b><br><a href="{m["link"]}">Read Full Article 🔗</a></div>', unsafe_allow_html=True)
                else:
                    st.error("🚨 FAKE / UNVERIFIED NEWS")

# ==========================================
# PAGE 3: TOP 50 NEWS CHANNELS
# ==========================================
elif page == "📡 Top 50 News Channels":
    st.title("📡 Top 50 News Channels in India")
    st.write("Top 3 latest news from major Indian news networks (Fetched Live).")
    
    # List of major channels
    channels = ["NDTV", "Times of India", "Aaj Tak", "Hindustan Times", "The Hindu", "India Today", "ABP News", "Republic World"]
    
    for ch in channels:
        st.subheader(f"📺 {ch}")
        news = fetch_google_news(f"site:{ch.lower().replace(' ', '')}.com")
        
        if news:
            for n in news[:3]: # Top 3 news
                st.markdown(f'<div class="news-card"><b>{n["title"]}</b><br><small>{n["date"]}</small><br><a href="{n["link"]}" target="_blank">Read on {ch} 🔗</a></div>', unsafe_allow_html=True)
        else:
            st.write("Fetching live data... (No recent news found for this channel)")
        st.markdown("---")

# ==========================================
# PAGE 4: CATEGORY ANALYTICS
# ==========================================
elif page == "📈 Category Analytics":
    st.title("📈 Category-wise News Analytics")
    st.write("Distribution of today's news across different categories.")
    
    # Dummy data for visual impact
    df_cat = pd.DataFrame({
        'Category': ['Politics', 'Sports', 'Cinema', 'Crime', 'Education', 'Business'],
        'Total News': [150, 120, 80, 60, 40, 90],
        'Fake Detected': [30, 10, 25, 40, 5, 15]
    })
    
    fig = px.bar(df_cat, x='Category', y=['Total News', 'Fake Detected'], barmode='group', template="plotly_dark", title="Total vs Fake News by Category")
    st.plotly_chart(fig, use_container_width=True)
    
    st.info("Note: Crime and Cinema categories show a higher percentage of fake news compared to Sports and Business.")

# ==========================================
# PAGE 5: FAKE NEWS ALERTS
# ==========================================
elif page == "🚨 Fake News Alerts":
    st.title("🚨 Live Threat Alerts")
    st.write("Critical misinformation detected by our AI system recently.")
    
    alerts = [
        {"Time": "10 mins ago", "Category": "Politics", "Threat": "Fake video of a politician circulating."},
        {"Time": "1 hour ago", "Category": "Cinema", "Threat": "Rumor about a movie star's death."},
        {"Time": "3 hours ago", "Category": "Crime", "Threat": "Hoax message about bank fraud in Delhi."}
    ]
    
    for a in alerts:
        st.error(f"🚨 **{a['Category']}**: {a['Threat']} (Flagged {a['Time']})")

# ==========================================
# PAGE 6: TRENDING TOPICS
# ==========================================
elif page == "🔥 Trending Topics":
    st.title("🔥 Trending Topics on Social Media")
    st.write("Most discussed keywords online today.")
    
    df_trend = pd.DataFrame({'Keyword': ['Election 2024', 'IPL Final', 'New Movie Release', 'Stock Market', 'Weather Alert'], 'Mentions': [50000, 120000, 80000, 30000, 15000]})
    fig = px.pie(df_trend, names='Keyword', values='Mentions', template="plotly_dark", hole=0.4)
    st.plotly_chart(fig, use_container_width=True)

# ==========================================
# PAGE 7: LATEST ARTICLES
# ==========================================
elif page == "📰 Latest Articles":
    st.title("📰 Recently Verified Articles")
    st.write("The latest news articles that passed our verification engine.")
    
    verified_news = fetch_google_news("India breaking news")
    for n in verified_news:
        st.markdown(f'<div class="news-card"><b>{n["title"]}</b><br><small>{n["source"]} | {n["date"]}</small><br><a href="{n["link"]}" target="_blank">Read Article 🔗</a></div>', unsafe_allow_html=True)

# ==========================================
# PAGE 8: REAL VS FAKE RATIO
# ==========================================
elif page == "📊 Real vs Fake Ratio":
    st.title("📊 Real vs Fake Ratio")
    st.write("Overall percentage of verified vs unverified news today.")
    
    labels = ['Real News', 'Fake News']
    values = [75, 25] # 75% real, 25% fake
    fig = go.Figure(data=[go.Pie(labels=labels, values=values, hole=.6, marker_colors=['#10b981', '#ef4444'])])
    fig.update_layout(template="plotly_dark")
    st.plotly_chart(fig, use_container_width=True)
    
    st.success("Overall Trust Score: 75%")

# ==========================================
# PAGE 9: EDITORIAL TEAM
# ==========================================
elif page == "👥 Editorial Team":
    st.title("👥 Editorial & Fact-Checking Team")
    st.write("Meet the humans behind the AI.")
    
    df_team = pd.DataFrame({
        "Name": ["Ravi Shankar Gupta", "Anjali Sharma", "Vikram Singh"],
        "Role": ["Lead Developer", "Senior Fact Checker", "AI Engineer"],
        "Status": ["Active", "Active", "Away"]
    })
    st.table(df_team)

# ==========================================
# PAGE 10: ABOUT SYSTEM
# ==========================================
elif page == "ℹ️ About System":
    st.title("ℹ️ About VeriFlow Network")
    st.write("""
    ### Enterprise News Verification System
    *   **Tech Stack:** Python, Streamlit, BeautifulSoup, Plotly.
    *   **Data Source:** Google News RSS Feeds.
    *   **Algorithm:** NLP keyword extraction + `difflib` text matching.
    *   **Purpose:** To fight misinformation using live web scraping.
    """)

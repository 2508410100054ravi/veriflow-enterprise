import streamlit as st
import requests
from bs4 import BeautifulSoup
import urllib.parse
import re
import difflib
import plotly.graph_objects as go
import time

st.set_page_config(page_title="Real-Time News Verifier", page_icon="🔍", layout="wide")

st.markdown("""
    <style>
    .main { background-color: #f8f9fa; }
    .stButton>button { background-color: #0d6efd; color: white; border-radius: 8px; }
    .stTextArea textarea { border-radius: 8px; }
    .stTabs [data-baseweb="tab"] { color: #0d6efd; font-weight: bold; }
    </style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3430/3430498.png", width=80)
    st.title("News Verifier Pro")
    st.markdown("---")
    st.info("Yeh ek AI-powered tool hai jo internet se live data fetch karke khabar ki sachai check karta hai.")

st.title("🛡️ Advanced Real-Time News Verifier")
st.markdown("Verify any news article against trusted live sources instantly.")

tab1, tab2, tab3 = st.tabs(["🔍 Live Verifier", "📊 Analytics Dashboard", "⚙️ How it Works"])

with tab1:
    st.subheader("Check News Authenticity")
    user_news = st.text_area("Paste the News Headline or Article here:", height=150, placeholder="Example: Akhilesh is the CM of Uttar Pradesh")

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
                    results.append({
                        "title": item.title.text,
                        "link": item.link.text,
                        "pubDate": item.pubDate.text,
                        "source": item.source.text if item.source else "Trusted Source"
                    })
                return results
        except Exception:
            return []
        return []

    if st.button("🚀 Verify News Now", use_container_width=True):
        if not user_news.strip():
            st.warning("⚠️ Please enter some news text first.")
        else:
            with st.spinner("Analyzing keywords and searching live web..."):
                time.sleep(1)
                input_words = get_important_words(user_news)
                
                if len(input_words) == 0:
                    st.warning("Please enter a valid sentence.")
                else:
                    query = " ".join(list(input_words)[:10]) 
                    articles = search_google_news(query)
                    matched_articles = []
                    
                    if articles:
                        for art in articles:
                            seq_similarity = difflib.SequenceMatcher(None, user_news.lower(), art['title'].lower()).ratio()
                            
                            if seq_similarity >= 0.75:
                                matched_articles.append(art)
                    
                    if matched_articles:
                        st.success("✅ VERIFIED REAL NEWS: This news matches with live trusted sources!")
                        st.balloons()
                        st.markdown("### 🔗 Verified Sources:")
                        for idx, art in enumerate(matched_articles, 1):
                            with st.expander(f"{idx}. {art['title']}"):
                                st.write(f"**Source:** {art['source']}")
                                st.markdown(f"[Read Full Article]({art['link']})")
                    else:
                        if not articles:
                            st.error("🚨 NETWORK ERROR / API BLOCKED")
                        else:
                            st.error("🚨 FAKE / UNVERIFIED NEWS WARNING!")
                            st.write("**Result:** No EXACT match found on trusted live internet sources.")
                            st.warning("Is specific claim ke liye koi verified news nahi mili. Ho sakta hai yeh khabar galat ho.")

import streamlit as st
from googlesearch import search
import urllib.request
from bs4 import BeautifulSoup
import re
import wikipediaapi

# পেজ সেটিংস
st.set_page_config(page_title="Dream Swap Hybrid Engine", page_icon="⚡", layout="wide")

# সিকিউরিটি লক
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    st.title("🔒 Secured Tech Portal")
    password = st.text_input("Enter PIN:", type="password")
    if password == "masum1234":
        st.session_state.authenticated = True
        st.rerun()
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []

# হাইব্রিড সার্চ অ্যালগরিদম (গুগল + নলেজ বেস)
def hybrid_ai_engine(query):
    final_response = ""
    
    # লেয়ার ১: ফ্রি নলেজ বেস সার্চ (যেমন উইকিপিডিয়া বা টেকনিক্যাল টার্মস)
    try:
        wiki = wikipediaapi.Wikipedia(user_agent='DreamSwapBot/1.0', language='en')
        # প্রশ্নের প্রথম ২টি শব্দ নিয়ে কম্পোনেন্ট খোঁজা (যেমন: Qualcomm, MediaTek, PMIC)
        words = query.split()
        keyword = words[0] if words else ""
        page = wiki.page(keyword)
        if page.exists():
            final_response += f"📘 **হার্ডওয়্যার ব্যাকগ্রাউন্ড নলেজ ({keyword}):**\n{page.summary[:250]}...\n\n"
    except:
        pass

    # লেয়ার ২: লাইভ গুগল সার্চ (ফোরাম ও সলিউশন স্ক্র্যাপার)
    try:
        search_results = list(search(query, num_results=2, lang="en"))
        if search_results:
            final_response += "🌐 **গুগল ও ফোরাম থেকে লাইভ সলিউশন ট্র্যাকিং:**\n\n"
            for i, url in enumerate(search_results, start=1):
                try:
                    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                    html = urllib.request.urlopen(req, timeout=4).read()
                    soup = BeautifulSoup(html, 'html.parser')
                    paragraphs = soup.find_all('p')
                    page_text = " ".join([p.get_text() for p in paragraphs[:3]])
                    cleaned_text = re.sub(r'\s+', ' ', page_text).strip()[:250]
                    
                    if cleaned_text:
                        final_response += f"📌 **সোর্স {i}:** {cleaned_text}...\n🔗 [লিংক]({url})\n\n"
                except:
                    continue
    except Exception as e:
        final_response += f"\n⚠️ লাইভ সার্চে সমস্যা হয়েছে: {str(e)}"

    if not final_response or len(final_response) < 50:
        return "দুঃখিত মাসুম ভাই, ডাটাবেজ বা গুগল সার্চে এই মুহূর্তে সুনির্দিষ্ট কোনো ডেটা পাওয়া যায়নি। কি-ওয়ার্ড পরিবর্তন করে দেখুন।"
        
    return final_response

# চ্যাট ইন্টারফেস
st.title("⚡ Dream Swap Hybrid AI Engine v3.0")
st.write("গুগল এবং ফ্রি টেকনিক্যাল নলেজ বেস কম্বাইন করে তৈরি আপনার নিজস্ব রিপেয়ারিং অ্যাসিস্ট্যান্ট।")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

if user_input := st.chat_input("মডেলসহ আপনার হার্ডওয়্যার সমস্যাটি লিখুন..."):
    with st.chat_message("user"):
        st.write(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    if user_input.lower() in ["hi", "hello", "hey", "সালাম"]:
        ai_answer = "হ্যালো মাসুম ভাই! হাইব্রিড ইঞ্জিন রেডি। আজকের প্রবলেম স্টেটমেন্টটি লিখুন।"
    else:
        with st.spinner("গুগল ও মাল্টিপল সোর্স থেকে ডেটা প্রসেস করা হচ্ছে..."):
            ai_answer = hybrid_ai_engine(user_input)
            
    with st.chat_message("assistant"):
        st.write(ai_answer)
    st.session_state.messages.append({"role": "assistant", "content": ai_answer})
    st.rerun()
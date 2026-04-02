import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="AI Trợ Lý", page_icon="🤖", layout="centered")
st.title("🤖 AI Trợ Lý Thông Minh")
st.caption("Hỏi bất cứ điều gì, tôi sẽ trả lời!")

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    api_key = st.text_input("Nhập Groq API Key:", type="password")
    if not api_key:
        st.stop()

client = Groq(api_key=api_key)

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Nhập câu hỏi của bạn..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Đang suy nghĩ..."):
            res = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": "Bạn là trợ lý AI thông minh, trả lời bằng tiếng Việt, rõ ràng và chính xác."}
                ] + st.session_state.messages
            )
            tra_loi = res.choices[0].message.content
            st.markdown(tra_loi)

    st.session_state.messages.append({"role": "assistant", "content": tra_loi})

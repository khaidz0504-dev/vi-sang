from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Lê Đình Công Huy", page_icon="💰", layout="wide")

# Ẩn khung mặc định của Streamlit và cho trang web chiếm trọn màn hình
st.markdown(
    """<style>
    header, footer, #MainMenu {display: none !important;}
    .block-container {padding: 0 !important; max-width: 100% !important;}
    iframe {height: 100vh !important; height: 100dvh !important; display: block;}
    </style>""",
    unsafe_allow_html=True,
)

html = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
components.html(html, height=800, scrolling=True)

from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="MR PHEAK — Digital & Gaming Services",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Remove default Streamlit padding/chrome so the app fills the screen cleanly
st.markdown(
    """
    <style>
      #MainMenu, footer, header { visibility: hidden; }
      .block-container {
        padding-top: 0.25rem !important;
        padding-bottom: 0rem !important;
        padding-left: 0rem !important;
        padding-right: 0rem !important;
        max-width: 100% !important;
      }
      iframe {
        border: none !important;
        width: 100% !important;
        height: 100vh !important;
        min-height: 640px !important;
        display: block !important;
      }
      html, body, .stApp {
        background: #f4f5fb;
        overflow: hidden;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

html_path = Path(__file__).parent / "index.html"
if not html_path.exists():
    st.error("Missing index.html file in the repository.")
    st.stop()

html_content = html_path.read_text(encoding="utf-8")

# Render the full self-contained MR PHEAK mobile-first storefront UI
components.html(html_content, height=900, scrolling=True)

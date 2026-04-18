import streamlit as st


def apply_page_config():
    st.set_page_config(
        page_title="SQL Agent",
        page_icon="🗄️",
        layout="wide",
    )


def apply_custom_css():
    st.markdown("""
        <style>
            /* Chat input pinned feel */
            .stChatInput {
                border-top: 1px solid #e0e0e0;
                padding-top: 0.5rem;
            }

            /* Tighten up expander padding */
            .streamlit-expanderContent {
                padding-top: 0.5rem;
                padding-bottom: 0.5rem;
            }

            /* Example question buttons */
            div[data-testid="stHorizontalBlock"] .stButton button {
                width: 100%;
                text-align: left;
                background-color: #f8f9fa;
                border: 1px solid #e0e0e0;
                border-radius: 8px;
                padding: 0.4rem 0.8rem;
                font-size: 0.875rem;
                color: #333;
            }

            div[data-testid="stHorizontalBlock"] .stButton button:hover {
                background-color: #eef2ff;
                border-color: #6366f1;
                color: #6366f1;
            }

            /* Code blocks in reasoning trace */
            .stCode {
                font-size: 0.8rem;
            }

            /* Sidebar width */
            section[data-testid="stSidebar"] {
                min-width: 260px;
                max-width: 320px;
            }
        </style>
    """, unsafe_allow_html=True)
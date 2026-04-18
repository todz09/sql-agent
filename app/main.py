import streamlit as st
from app.agent.executor import build_agent
from app.ui.styles import apply_page_config, apply_custom_css
from app.ui.components import (
    render_page_header,
    render_example_questions,
    render_chat_history,
    render_user_message,
    render_assistant_response,
)

apply_page_config()
apply_custom_css()

@st.cache_resource
def get_agent():
    return build_agent()

agent_executor = get_agent()

render_page_header()

clicked_example = render_example_questions()
if clicked_example:
    st.session_state["prefill"] = clicked_example

if "messages" not in st.session_state:
    st.session_state.messages = []

render_chat_history()

prefill = st.session_state.pop("prefill", "")
user_input = st.chat_input("Ask a question about the data...") or prefill

if user_input:
    render_user_message(user_input)
    render_assistant_response(agent_executor, user_input)
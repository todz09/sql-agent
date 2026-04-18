import streamlit as st


def render_page_header():
    st.title("🗄️ SQL Agent")
    st.caption("Ask questions in plain English — the agent writes and runs the SQL for you.")


from typing import Optional

def render_example_questions() -> Optional[str]:
    """Renders example question buttons. Returns the clicked question or None."""
    examples = [
        "How many employees are in each department?",
        "Who are the top 3 highest-paid employees?",
        "Which active projects are over budget vs department budget?",
        "List all employees hired after 2021 who are still active.",
        "What is the average salary by department?",
        "Which employees are assigned to more than one project?",
        "Show me all projects and the number of team members on each.",
        "Who is the highest-paid person in the Data Science department?",
    ]
    with st.expander("💡 Example questions", expanded=False):
        for q in examples:
            if st.button(q, key=f"example_{q}"):
                return q
    return None


def render_chat_history():
    """Renders all previous messages from session state."""
    for msg in st.session_state.get("messages", []):
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if msg["role"] == "assistant" and "steps" in msg:
                render_reasoning_trace(msg["steps"])


def render_reasoning_trace(steps: list):
    """Renders the agent's tool calls and observations in an expander."""
    if not steps:
        return
    with st.expander("🔍 Agent reasoning"):
        for i, (action, observation) in enumerate(steps, 1):
            st.markdown(f"**Step {i}:** `{action.tool}({action.tool_input})`")
            st.code(str(observation), language="text")


def render_user_message(content: str):
    st.session_state.messages.append({"role": "user", "content": content})
    with st.chat_message("user"):
        st.markdown(content)


def render_assistant_response(agent_executor, user_input: str):
    """Invokes the agent and renders the response with reasoning trace."""
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                result = agent_executor.invoke({"input": user_input})
                answer = result["output"]
                steps = result.get("intermediate_steps", [])
            except Exception as e:
                answer = f"❌ Error: {e}"
                steps = []

        st.markdown(answer)
        render_reasoning_trace(steps)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "steps": steps,
    })
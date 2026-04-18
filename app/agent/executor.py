from langchain_groq import ChatGroq
from langchain.agents import AgentExecutor, create_react_agent
from app.agent.prompts import get_prompt
from app.tools.schema_tools import list_tables, get_table_schema
from app.tools.query_tools import run_sql_query
from app.config import GROQ_API_KEY, MODEL_NAME


def build_agent() -> AgentExecutor:
    llm = ChatGroq(
        api_key=GROQ_API_KEY,
        model_name=MODEL_NAME,
        temperature=0,
    )

    tools = [list_tables, get_table_schema, run_sql_query]

    prompt = get_prompt()

    agent = create_react_agent(llm=llm, tools=tools, prompt=prompt)

    return AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        max_iterations=10,
        handle_parsing_errors=True,
        return_intermediate_steps=True,
    )
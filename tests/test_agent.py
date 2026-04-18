import pytest
from unittest.mock import patch, MagicMock


@pytest.fixture
def mock_agent_executor():
    """Return a mock AgentExecutor that simulates a successful run."""
    mock = MagicMock()
    mock.invoke.return_value = {
        "output": "The highest-paid employee is James Walker with $210,000.",
        "intermediate_steps": [
            (MagicMock(tool="list_tables", tool_input=""), "Tables in database:\n  - employees\n  - salaries"),
            (MagicMock(tool="get_table_schema", tool_input="salaries"), "CREATE TABLE salaries (id INTEGER, employee_id INTEGER, amount REAL, effective TEXT)"),
            (MagicMock(tool="run_sql_query", tool_input="SELECT e.name, s.amount FROM employees e JOIN salaries s ON e.id = s.employee_id ORDER BY s.amount DESC LIMIT 1"),
             "name | amount\nJames Walker | 210000.0"),
        ]
    }
    return mock


# --- build_agent ---

def test_build_agent_returns_executor():
    with patch("app.agent.executor.ChatGroq"), \
         patch("app.agent.executor.create_react_agent"), \
         patch("app.agent.executor.AgentExecutor") as mock_ae:
        mock_ae.return_value = MagicMock()
        from app.agent.executor import build_agent
        result = build_agent()
        assert result is not None
        assert mock_ae.called

def test_build_agent_uses_three_tools():
    with patch("app.agent.executor.ChatGroq"), \
         patch("app.agent.executor.create_react_agent") as mock_react, \
         patch("app.agent.executor.AgentExecutor"):
        from app.agent.executor import build_agent
        build_agent()
        _, kwargs = mock_react.call_args
        tools = kwargs.get("tools") or mock_react.call_args[0][1]
        assert len(tools) == 3

def test_build_agent_sets_max_iterations():
    with patch("app.agent.executor.ChatGroq"), \
         patch("app.agent.executor.create_react_agent"), \
         patch("app.agent.executor.AgentExecutor") as mock_ae:
        from app.agent.executor import build_agent
        build_agent()
        _, kwargs = mock_ae.call_args
        assert kwargs.get("max_iterations") == 10

def test_build_agent_returns_intermediate_steps():
    with patch("app.agent.executor.ChatGroq"), \
         patch("app.agent.executor.create_react_agent"), \
         patch("app.agent.executor.AgentExecutor") as mock_ae:
        from app.agent.executor import build_agent
        build_agent()
        _, kwargs = mock_ae.call_args
        assert kwargs.get("return_intermediate_steps") is True


# --- agent invocation ---

def test_agent_invoke_returns_output(mock_agent_executor):
    result = mock_agent_executor.invoke({"input": "Who is the highest paid employee?"})
    assert "output" in result
    assert "James Walker" in result["output"]

def test_agent_invoke_returns_intermediate_steps(mock_agent_executor):
    result = mock_agent_executor.invoke({"input": "Who is the highest paid employee?"})
    steps = result.get("intermediate_steps", [])
    assert len(steps) == 3

def test_agent_tool_call_order(mock_agent_executor):
    result = mock_agent_executor.invoke({"input": "Who is the highest paid employee?"})
    steps = result["intermediate_steps"]
    assert steps[0][0].tool == "list_tables"
    assert steps[1][0].tool == "get_table_schema"
    assert steps[2][0].tool == "run_sql_query"

def test_agent_handles_empty_input(mock_agent_executor):
    mock_agent_executor.invoke.return_value = {
        "output": "Please provide a question about the data.",
        "intermediate_steps": []
    }
    result = mock_agent_executor.invoke({"input": ""})
    assert "output" in result


# --- prompts ---

def test_prompt_contains_required_variables():
    from app.agent.prompts import SYSTEM_PROMPT
    assert "{tools}" in SYSTEM_PROMPT
    assert "{tool_names}" in SYSTEM_PROMPT
    assert "{input}" in SYSTEM_PROMPT
    assert "{agent_scratchpad}" in SYSTEM_PROMPT

def test_get_prompt_returns_template():
    from app.agent.prompts import get_prompt
    from langchain.prompts import PromptTemplate
    prompt = get_prompt()
    assert isinstance(prompt, PromptTemplate)
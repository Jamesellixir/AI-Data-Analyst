import matplotlib
matplotlib.use("Agg")  # MUST be first — non-interactive backend for Streamlit
import matplotlib.pyplot as plt

import pandas as pd
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_experimental.agents import create_pandas_dataframe_agent

load_dotenv()


def build_agent(df: pd.DataFrame):
    """
    Build a LangChain pandas dataframe agent.
    Translates natural language questions into pandas code and executes it.
    """
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

    agent = create_pandas_dataframe_agent(
        llm=llm,
        df=df,
        agent_type="tool-calling",
        verbose=True,          # Shows generated code in terminal — great for debugging
        allow_dangerous_code=True,  # Required from LangChain v0.2 — see README
        handle_parsing_errors=True,
    )
    return agent


def ask_agent(agent, question: str) -> dict:
    """
    Ask the agent a question.
    Returns the text answer and any matplotlib figure generated.
    """
    plt.close("all")  # Clear previous figures

    try:
        result = agent.invoke({"input": question})
        text_answer = result.get("output", str(result))
    except Exception as e:
        text_answer = (
            f"I ran into an error analysing that: {str(e)}. "
            "Try rephrasing the question."
        )

    # Capture any chart generated during execution
    fig = plt.gcf() if plt.get_fignums() else None

    return {"answer": text_answer, "figure": fig}
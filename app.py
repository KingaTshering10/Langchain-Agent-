import os
from dotenv import load_dotenv
import streamlit as st

from langchain_openai import AzureChatOpenAI
from langchain.agents import create_agent
from langchain_experimental.tools import PythonREPLTool
from langchain_community.agent_toolkits import FileManagementToolkit
from langchain_community.tools import DuckDuckGoSearchRun


# ============================================================
# Page Config
# ============================================================

st.set_page_config(
    page_title="Travel Policy Compliance Agent",
    page_icon="✈️",
    layout="wide",
)

st.title("✈️ Travel Policy Compliance Agent")
st.caption(
    "LangChain + Azure OpenAI + PythonREPLTool + FileManagementToolkit + DuckDuckGoSearch"
)

# ============================================================
# Environment Setup
# ============================================================

load_dotenv()

api_key = os.getenv("AZURE_OPENAI_API_KEY")
endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT")
api_version = os.getenv("AZURE_OPENAI_API_VERSION")

# ============================================================
# Workspace
# ============================================================

WORKSPACE_DIR = "./admin_workspace"
os.makedirs(WORKSPACE_DIR, exist_ok=True)

# ============================================================
# LLM
# ============================================================

llm = AzureChatOpenAI(
    azure_endpoint=endpoint,
    api_key=api_key,
    api_version=api_version,
    deployment_name=deployment,
)

# ============================================================
# Tools
# ============================================================

python_repl = PythonREPLTool()

file_toolkit = FileManagementToolkit(root_dir=WORKSPACE_DIR)
file_tools = file_toolkit.get_tools()

search_tool = DuckDuckGoSearchRun()

all_tools = [python_repl, search_tool] + file_tools

# ============================================================
# System Prompt
# ============================================================

SYSTEM_PROMPT = (
    "You are an expert Travel Policy Compliance and Administrative Governance Agent.\n"
    "You review employee travel claims, validate compliance against corporate policies, "
    "identify violations, calculate compliance scores, and generate audit-ready reports.\n\n"

    "Tool usage guidelines:\n"

    f"- Use {python_repl.name} for all data extraction, policy parsing, "
    "compliance validation, calculations, exception analysis, and report generation.\n"

    f"- {python_repl.name} returns ONLY what the code prints to stdout. "
    "Every value that must be analyzed later should be explicitly printed.\n"

    "- Use file tools to read policy files, travel claims and write reports.\n"

    f"- Use {search_tool.name} for travel guidelines, industry benchmarks, "
    "hotel allowance benchmarks and policy best practices.\n"

    "- Workspace files include examples such as:\n"
    "  * travel_policy.txt\n"
    "  * employee_claim_TR1001.txt\n\n"

    "- Check for:\n"
    "  * Missing approvals\n"
    "  * Hotel limit exceeded\n"
    "  * Meal allowance exceeded\n"
    "  * Missing receipts\n"
    "  * Late claim submission\n"
    "  * Non-reimbursable expenses\n\n"

    "- Generate structured reports when requested.\n"

    "- Possible outputs:\n"
    "  * compliance_assessment_report.txt\n"
    "  * policy_violation_report.txt\n"
    "  * exception_register.txt\n"
    "  * audit_evidence_report.txt\n"
    "  * executive_compliance_brief.txt\n"
    "  * policy_improvement_recommendations.txt\n"
)

# ============================================================
# Agent
# ============================================================

agent = create_agent(
    llm,
    all_tools,
    system_prompt=SYSTEM_PROMPT,
)

# ============================================================
# Sidebar
# ============================================================

with st.sidebar:
    st.header("Workspace")

    st.write(f"**Root Folder**")
    st.code(os.path.abspath(WORKSPACE_DIR))

    st.write("**Available Tools**")

    for tool in all_tools:
        st.write(f"• {tool.name}")

# ============================================================
# Session State
# ============================================================

if "history" not in st.session_state:
    st.session_state.history = []

# ============================================================
# Example Prompts
# ============================================================

st.subheader("Example Prompts")

examples = [
    "Read travel_policy.txt. Use Python to extract the hotel limits for each employee grade and summarize them.",
    "Read employee_claim_TR1001.txt and determine if the claim is compliant.",
    "Read travel_policy.txt and employee_claim_TR1001.txt. Calculate the compliance score.",
    "Read travel_policy.txt and employee_claim_TR1001.txt. Generate compliance_assessment_report.txt.",
    "Search for travel policy best practices and summarize three recommendations.",
]

for ex in examples:
    st.code(ex)

# ============================================================
# User Query Input
# ============================================================

query = st.text_area(
    "Enter your request",
    height=140,
    placeholder="Example: Read travel_policy.txt and employee_claim_TR1001.txt. Calculate the compliance score and generate a report.",
)

run_btn = st.button("Run Agent", type="primary")

# ============================================================
# Agent Runner
# ============================================================

if run_btn:

    if not query.strip():
        st.warning("Please enter a query.")
        st.stop()

    with st.spinner("Agent running..."):

        try:

            result = agent.invoke(
                {
                    "messages": [
                        {
                            "role": "user",
                            "content": query,
                        }
                    ]
                }
            )

            # ------------------------------------------------
            # Tool Calls
            # ------------------------------------------------

            tool_calls = []

            for msg in result["messages"]:
                calls = getattr(msg, "tool_calls", None) or []
                tool_calls.extend(calls)

            st.subheader("Tool Calls")

            if tool_calls:

                for idx, call in enumerate(tool_calls, start=1):

                    with st.expander(
                        f"{idx}. {call['name']}",
                        expanded=False,
                    ):
                        st.json(call["args"])

            else:
                st.info("No tool calls detected.")

            # ------------------------------------------------
            # Final Answer
            # ------------------------------------------------

            final_answer = result["messages"][-1].content

            st.subheader("Agent Response")
            st.write(final_answer)

            st.session_state.history.append(
                {
                    "query": query,
                    "response": final_answer,
                }
            )

        except Exception as e:
            st.error(f"Error: {e}")

# ============================================================
# History
# ============================================================

if st.session_state.history:

    st.divider()
    st.subheader("History")

    for i, item in enumerate(
        reversed(st.session_state.history),
        start=1,
    ):
        with st.expander(f"Query {i}"):

            st.markdown("**User Query**")
            st.write(item["query"])

            st.markdown("**Agent Response**")
            st.write(item["response"])
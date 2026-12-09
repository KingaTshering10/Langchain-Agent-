# LangChain Agent Demos

**Review a travel claim in Streamlit or turn a support request into a ticket from your terminal.**

[Quick start](#quick-start) · [Travel compliance](#travel-compliance) · [Support tickets](#support-tickets) · [Tool notebook](#tool-notebook)

---

| Demo | What you can try | Entry point |
| --- | --- | --- |
| **Travel compliance** | Compare a fictional expense claim with policy limits and inspect the agent’s tool calls. | [`app.py`](app.py) |
| **Support tickets** | Give the assistant an issue and a demo email address, then open the generated ticket. | [`5support-ticket-agent.py`](5support-ticket-agent.py) |
| **Tool notebook** | Explore how LangChain connects Azure OpenAI to file, Python, and search tools. | [`agents_tools.ipynb`](agents_tools.ipynb) |

## Quick start

You’ll need Python and an Azure OpenAI chat deployment with tool-calling support.

```bash
git clone https://github.com/KingaTshering10/Langchain-Agent-.git
cd Langchain-Agent-
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

On Windows PowerShell, activate the environment with `.\.venv\Scripts\Activate.ps1`.

Fill in the four settings in [`.env.example`](.env.example) in your local `.env` file. Use your Azure OpenAI endpoint, API key, API version, and deployment name.

## Travel compliance

```bash
streamlit run app.py
```

> Read `travel_policy.txt` and `employee_claim_TR1001.txt`. Determine whether the claim is compliant.

The fictional claim lists **BTN 1,250** in meals against a **BTN 1,000** daily cap. The expected finding is a **BTN 250** excess. Expand **Tool Calls** in Streamlit to see which tools the model invoked.

```mermaid
flowchart TD
    Prompt[Streamlit prompt] --> Agent[LangChain agent with Azure OpenAI]
    Agent --> Files[Read policy and claim]
    Agent --> Python[Python calculations]
    Agent --> Search[Web search for benchmarks]
    Files --> Result[Compliance response]
    Python --> Result
    Search --> Result
```

The agent selects tools based on the prompt. Try the other [sample prompts](test_prompts.txt) for report writing and policy benchmarking.

> [!IMPORTANT]
> Run the Streamlit demo locally in a trusted environment with fictional data. It gives the agent access to a Python REPL, file tools, and web search.

## Support tickets

```bash
python 5support-ticket-agent.py
```

> I can’t connect to the office Wi-Fi. My email is demo@example.com.

The assistant collects an email address and an issue description, then calls `support_ticket` to write a local `ticket-*.txt` file.

## Tool notebook

Open [`agents_tools.ipynb`](agents_tools.ipynb) in Jupyter or VS Code. Select the environment from the quick start to step through model setup, tool registration, and agent calls.

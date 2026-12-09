<p align="center">
  <img src="docs/readme-banner.svg" alt="LangChain Agent Demos" width="960">
</p>

<p align="center">
  <a href="#quick-start"><strong>Quick start</strong></a> ·
  <a href="#travel-compliance">Travel compliance</a> ·
  <a href="#support-tickets">Support tickets</a> ·
  <a href="#tool-notebook">Tool notebook</a>
</p>

---

<table>
  <tr>
    <td width="33%">
      <strong>✈️ Travel compliance</strong>
      <p>Review a fictional expense claim and inspect the agent’s tool calls in Streamlit.</p>
      <a href="app.py">View the app →</a>
    </td>
    <td width="33%">
      <strong>🎫 Support tickets</strong>
      <p>Describe an issue in the terminal and open the ticket the assistant creates.</p>
      <a href="5support-ticket-agent.py">View the script →</a>
    </td>
    <td width="34%">
      <strong>📓 Tool notebook</strong>
      <p>Walk through Azure OpenAI setup and experiment with Python, file, and search tools.</p>
      <a href="agents_tools.ipynb">Open the notebook →</a>
    </td>
  </tr>
</table>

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

| Meals claimed | Daily cap | Expected finding |
| ---: | ---: | ---: |
| BTN 1,250 | BTN 1,000 | **BTN 250 over the cap** |

Expand **Tool Calls** in Streamlit to see which tools the model invoked.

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

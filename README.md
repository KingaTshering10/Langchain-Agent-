# LangChain Agent Demos

Two Python demos using Azure OpenAI. The Streamlit app reviews travel claims against a policy, and the support ticket script demonstrates tool calling.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Fill in the four Azure OpenAI settings in `.env` using your deployment details.

## Run the demos

| Demo | Command or file |
| --- | --- |
| Travel policy compliance | `streamlit run app.py` |
| Support ticket agent | `python 5support-ticket-agent.py` |
| Notebook walkthrough | Open `agents_tools.ipynb` in Jupyter |

Try the prompts in `test_prompts.txt` with the fictional policy and travel claim in `admin_workspace/`. The sample claim exceeds the daily meal cap by BTN 250.

Run the travel demo locally in a trusted environment. It exposes a Python REPL, file tools and web search to the agent. Use fictional data when trying it out.

🧠 AI Debate Crew — Powered by CrewAI & Ollama
📖 Project Overview

AI Debate Crew is an autonomous multi-agent system that simulates structured debates using local LLMs.
Agents take roles (debater for/against, judge, optional researcher) and run a short pipeline that produces three Markdown outputs: propose.md, oppose.md, and decide.md.

This repo was scaffolded with the CrewAI CLI and configured to run using Ollama models locally — so you can run debates without sending data to external APIs. 



✨ What makes this project cool

🔁 Autonomous multi-agent workflow — agents run sequential tasks (propose → oppose → decide).

🖥️ Local-first — uses Ollama to run LLMs locally (privacy & offline use). 
Ollama Docs

🧩 Modular YAML configs — agents and tasks are defined in src/debat/config/*.yaml.

📂 Automatic output — debate text files are saved to src/debat/output/.

🚀 Quick Start — create / run this project (step-by-step)

These steps assume you already have Python 3.10+ installed and a working terminal on Windows. Adjust for macOS/Linux as needed.

1) Install prerequisites

Install CrewAI (CLI & Python package):

pip install crewai
# if you need extra tools:
pip install 'crewai[tools]'


(official installation docs and package: CrewAI). 
CrewAI Documentation


Install Ollama (local model runtime) and any models you want:

# Example install via Ollama's installer script:
curl -fsSL https://ollama.com/install.sh | sh

# then pull a model, e.g.:
ollama pull llama3.2


(see Ollama download/docs). 
Ollama

(Optional) Install the Ollama Python package if you plan to call the API from Python:

pip install ollama


(official Ollama python lib). 
GitHub

2) Create the Crew (how this repo was created)

You used the CrewAI CLI to scaffold the project. Example interactive steps you followed:

# from your project folder
crewai create crew debat
# then select provider: 7 (ollama)
# then select model: 1 (ollama/llama3.1)  <-- as you did


That generated the debat/ folder with:

pyproject.toml, .env

src/debat/crew.py, main.py

src/debat/config/agents.yaml and tasks.yaml

src/debat/tools/custom_tool.py

src/debat/output/ (where outputs are saved)

3) Configure your environment

Make sure ollama is running (the REST API is available at http://localhost:11434 by default). 
Ollama Docs

Make sure .env contains any provider/model settings that CrewAI wrote when you scaffolded the project (the CLI usually writes these automatically).

4) Run the debate

From the project root:

# run via crewai
crewai run

# OR run the Python entrypoint
cd src/debat
python main.py


By default the motion used is:

There needs to be strict laws to regulate LLMs


Change the motion in src/debat/main.py by editing the inputs dict.

🗂️ Project Structure (short)
debat/
├── pyproject.toml
├── .env
├── src/debat/
│   ├── crew.py           # crew, agents and task bindings
│   ├── main.py           # runner; sets motion & kickoff
│   ├── config/
│   │   ├── agents.yaml
│   │   └── tasks.yaml
│   ├── tools/
│   │   └── custom_tool.py
│   └── output/
│       ├── propose.md
│       ├── oppose.md
│       └── decide.md

🧾 Example outputs (what to expect)

propose.md — pro-regulation argument: risks (disinformation, privacy, moderation), proposed laws/guidelines.

oppose.md — anti-regulation argument: overregulation stifles innovation; prefer industry standards.

decide.md — judge’s decision and rationale (for the saved debate, it favored the pro-regulation side).

You already have these three files saved in src/debat/output/ (I remembered and stored that earlier).


❓ Why CrewAI might not be preferred for Ollama models (short explainer)

Both CrewAI and Ollama are powerful tools but they solve different problems. Here are common reasons teams sometimes prefer using Ollama directly (CLI/API/SDK) rather than via an extra orchestration layer like CrewAI — framed as practical trade-offs rather than absolute rules:

Local-first API & features (fewer layers = fewer surprises).
Ollama exposes a full local REST API and CLI for model loading, generation and streaming. Using Ollama directly avoids an extra abstraction layer between your code and the runtime, giving you more direct control of advanced options (streaming, model load/unload, low-level generation options). 


Performance / resource control.
When you host models locally (heavy RAM/VRAM usage), careful control of model lifecycle (load/unload, GPU/CPU offloading) matters. Direct use of Ollama can let you tune these behaviors precisely; adding orchestration layers can add overhead or hide tuning knobs. 


Rapid Ollama feature changes.
Ollama’s capabilities and CLI/API evolve quickly (new models, GUI tools, and deployment options). Wrappers or integrations (like third-party frameworks) sometimes lag behind or need extra maintenance to support the newest features. There are examples where dependency or compatibility issues arise with ecosystem packages. 

Simplicity & debugging.
If something goes wrong (model crashes, memory spikes, or API errors), debugging is often simpler when the number of moving parts is smaller. Directly calling http://localhost:11434 or using the official ollama Python package can simplify diagnostics. 


When CrewAI is a better fit.
That said — CrewAI shines when you want agent orchestration, YAML-based task/agent configs, and higher-level workflows (multi-agent interactions, tools). If your project needs those patterns, CrewAI is an excellent choice. If your primary goal is tightly controlling local model runtime behavior, you may prefer speaking to Ollama directly.


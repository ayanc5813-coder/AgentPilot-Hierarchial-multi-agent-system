
# AgentPilot

In my exploration of building multi-agent systems, we have investigated AutoGen, CrewAI, LangGraph, and MetaGPT, but failed to find a multi-agent system that intuitively makes multi-agent systems more efficient. We have found that most examples provided by these frameworks could be accomplished with just one agent. We reimplemented the multi-agent examples using only one agent with a set of self-defined tools. However, we then realized that this system is not scalable when we have more and more tools. But if we can categorize the agents with different sets of tools into categories, then we are building a hierarchy of agents, where we could accomplish more types of tasks. At the same time, because of this design, the execution of sub-agents is naturally parallelized by parallel function calling, since agents use sub-agents as tools.





## ✈️ 1. Getting Started

### (1) Installation
From PyPI: https://pypi.org/project/AgentPilot/
```
pip install AgentPilot 
```

Set up locally
First set up virtual environment, and allow your code to be able to see 'litemultiagent'
```bash
python3 -m venv venv
. venv/bin/activate
pip install -e .
```
Then please create a .env file, and update your API keys:

```bash
cp .env.example .env
```

#### (Optional) Supabase Database Set Up
If you want to save log to Supabase. Set up a Supabase project and retrieve the database URL from: https://supabase.com/dashboard/project/[PROJECT_NAME]/settings/database.

The DATABASE_URL follows: postgresql://<username>:<password>@<host>:<port>/<database>. You can get this from Project Settings -> Database -> Connection string.

Save this URL in the .env file as SUPABASE_DATABASE_URL. Then, run:

```bash
python supabase_db_setup.py
```
This will create the multiagent table in your database



### (2) Quickstart
After setting up your API keys, you can explore the examples in the examples folder:
* The atomic agent uses functions as its tools.
* The composite agent can utilize sub-agents as tools while also leveraging functions.

```bash
python examples/atomic/IOAgent.py   
```
```bash
python examples/composite/MasterAgent.py
```

### (3) Generate and register tools at runtime
```bash
python examples/new_tool/add_llm_generated_function_example.py
```










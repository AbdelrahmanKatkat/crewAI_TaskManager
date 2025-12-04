# Learning Guide: Task Manager Example

This guide walks you through every part of the Task Manager project. By the end, you'll understand exactly how MCP and CrewAI work together.

## 🗺️ The Big Picture

We are building a system where:
1. **You** give a messy list of tasks
2. **CrewAI Agents** (the "brains") organize and plan them
3. **MCP Server** (the "hands") stores and retrieves the data

## 👣 Step-by-Step Walkthrough

### Step 1: The MCP Server (`mcp_server/server.py`)

This is where data lives. Think of it as a database with a voice.

**Key Concepts:**
- **Server**: The main object that listens for requests.
- **Tools**: Functions that DO things (add tasks, list tasks).
- **Resources**: Functions that READ things (productivity tips).

**Try it:**
Run the server and test it with the inspector:
```bash
npx @modelcontextprotocol/inspector python mcp_server/server.py
```
Try calling `add_task` with `title="Test Task"`.

### Step 2: The Tool Wrappers (`crewai_agents/tools.py`)

CrewAI doesn't speak "MCP" natively yet, so we need a translator.

**Key Concepts:**
- **SimpleMCPClient**: Handles the low-level communication (JSON-RPC over stdio).
- **Tool Classes**: `AddTaskTool`, `ListTasksTool`. These look like normal CrewAI tools but secretly call the MCP server.

**Why we need this:**
It allows our agents to say "Add Task" without worrying about JSON-RPC, processes, or networking.

### Step 3: The Agents (`crewai_agents/agents.py`)

Here we define our digital workers.

**The Team:**
1. **Organizer**: Loves structure. Takes messy text and saves clean tasks to the MCP server.
2. **Prioritizer**: Loves efficiency. Reads tasks from the server and decides what's important.
3. **Writer**: Loves communication. Takes the prioritized list and writes a nice plan.

**Notice:**
- Only the Organizer and Prioritizer need MCP tools.
- The Writer just uses the output from the previous agents.

### Step 4: The Tasks (`crewai_agents/tasks.py`)

Agents need instructions. These are the "prompts" that tell them what to do.

**Flow:**
1. **Organize Task**: "Take this text -> Save to MCP"
2. **Prioritize Task**: "Read from MCP -> Rank them"
3. **Plan Task**: "Take rankings -> Write document"

### Step 5: The Main Loop (`crewai_agents/main.py`)

This ties it all together.

1. Connects to MCP Server
2. Creates Agents
3. Creates Tasks
4. Runs the Crew

## 🧪 Experiments to Try

Now that you understand the pieces, try changing them:

1. **Add a "Delete" feature**:
   - Add `delete_task` to `server.py`
   - Add `DeleteTaskTool` to `tools.py`
   - Give the tool to the Organizer agent

2. **Change the Personality**:
   - Change the Writer agent's `backstory` to be a "Drill Sergeant" or a "Supportive Grandma".
   - See how the output changes!

3. **Add a new Resource**:
   - Add a "motivational_quote" resource to `server.py`.
   - Have the Writer agent read it and include it in the plan.

## 🎓 Final Exam

Can you answer these?

1. Where are the tasks actually stored? (Hint: `server.py`)
2. Which agent actually saves data? (Hint: Organizer)
3. How do agents talk to the server? (Hint: `tools.py`)

If you can answer these, you're ready to build your own MCP systems!

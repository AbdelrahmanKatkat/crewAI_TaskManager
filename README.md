# Task Manager - MCP + CrewAI Learning Example

A beginner-friendly example that teaches you how to combine MCP servers with CrewAI agents.

## 🎯 What You'll Learn

✅ **MCP Basics** - How to create tools and resources  
✅ **CrewAI Basics** - How to create AI agents that work together  
✅ **Integration** - How to connect MCP tools with CrewAI agents  
✅ **Python Patterns** - Clean, readable code with explanations  
✅ **Why & How** - Every step explained in detail

## 📚 What This Example Does

This is a **Task Management System** powered by AI:

1. **MCP Server** provides task management tools:
   - Add tasks
   - List tasks
   - Mark tasks complete
   - Get productivity tips

2. **CrewAI Agents** help you organize:
   - **Organizer Agent** - Categorizes and structures tasks
   - **Prioritizer Agent** - Ranks tasks by importance
   - **Writer Agent** - Creates clear action plans

3. **Together** - You give messy ideas, AI gives you organized action plan!

### Example Flow

**You say:** "I need to learn Python, clean my room, and build an app"

**AI does:**
1. Organizer categorizes: Learning, Home, Projects
2. Prioritizer ranks by importance
3. Writer creates a detailed action plan

**You get:**
```markdown
# Your Action Plan

## High Priority
1. Learn Python basics (1-2 hours daily)
   - Start with python.org tutorial
   
## Medium Priority  
2. Build simple app (after Python basics)
   - Apply what you learned
   
## Low Priority
3. Clean room (30 minutes)
   - Quick daily tidying
```

## 📁 Project Structure

```
task-manager-mcp-crewai/
├── README.md                    # This file
├── LEARNING_GUIDE.md           # Step-by-step tutorial
├── requirements.txt            # Python dependencies
│
├── mcp_server/
│   └── server.py               # MCP server (task tools)
│
├── crewai_agents/
│   ├── main.py                 # CrewAI crew runner
│   ├── agents.py               # Agent definitions
│   ├── tasks.py                # Task definitions
│   └── tools.py                # MCP tool wrappers
│
└── examples/
    └── sample_output.md        # Example AI output
```

## 🚀 Quick Start

```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up OpenAI API key
# Create .env file with:
# OPENAI_API_KEY=your_key_here

# 5. Test MCP Server
python mcp_server/server.py

# 6. Run CrewAI (in new terminal)
python crewai_agents/main.py
```

## 💡 How It Works

### Part 1: MCP Server (The Tools)

The MCP server provides **tools** that can:
- Store tasks in memory
- Retrieve task lists
- Mark tasks as complete
- Provide productivity resources

**Why MCP?**
- Standardized way to expose functions to AI
- Type-safe with validation
- Works with any MCP client
- Reusable across different AI systems

### Part 2: CrewAI Agents (The Intelligence)

CrewAI agents are **AI workers** that:
- Have specific roles (organizer, prioritizer, writer)
- Use MCP tools to get/save data
- Work together in sequence
- Produce structured output

**Why CrewAI?**
- Multiple agents = better results
- Each agent specializes in one thing
- Agents collaborate automatically
- Built-in memory and context

### Part 3: Integration (The Magic)

We connect them by:
1. CrewAI agents call MCP tools
2. MCP tools store/retrieve data
3. Each agent builds on previous work
4. Final output is polished and organized

## 📖 Learning Path

### Level 1: Understand MCP Server
1. Read `mcp_server/server.py`
2. See how tools are defined
3. Understand resources
4. Run and test with MCP Inspector

### Level 2: Understand CrewAI
1. Read `crewai_agents/agents.py`
2. See how agents are created
3. Understand agent roles
4. Read `crewai_agents/tasks.py` for task flow

### Level 3: Understand Integration
1. Read `crewai_agents/tools.py`
2. See how MCP tools wrap for CrewAI
3. Understand the data flow
4. Run the complete system

### Level 4: Experiment
1. Add a "delete_task" tool
2. Create a "motivator" agent
3. Modify the output format
4. Build on this foundation!

## 🎓 Key Concepts Explained

### What is a "Tool"?

A tool is a **function** that AI can call:

```python
@server.call_tool()
async def add_task(title: str, description: str) -> list[TextContent]:
    """Add a new task to the list"""
    # Store the task
    # Return confirmation
```

**Why tools?**
- AI can't do everything (store data, calculate, search)
- Tools extend AI capabilities
- Standardized interface

### What is an "Agent"?

An agent is an **AI with a job**:

```python
Agent(
    role='Task Organizer',
    goal='Categorize and structure tasks logically',
    backstory='You are an expert at organization...'
)
```

**Why agents?**
- Break complex work into specialized roles
- Each focuses on one thing
- Better quality than one big AI

### What is a "Crew"?

A crew is **agents working together**:

```python
Crew(
    agents=[organizer, prioritizer, writer],
    tasks=[organize_task, prioritize_task, write_task]
)
```

**Why crews?**
- Sequential workflow
- Each builds on previous
- Coordinated effort

## 🛠️ Customization Ideas

Once you understand this example, try:

### Easy
- Add a "due_date" field to tasks
- Create a "filter_by_category" tool
- Add a "motivator" agent that encourages you

### Medium
- Store tasks in a JSON file instead of memory
- Add priority levels (high/medium/low)
- Create a "weekly planner" agent

### Advanced
- Use SQLite database
- Add recurring tasks
- Create a web interface
- Integrate with calendar APIs

## 🐛 Troubleshooting

**"No module named 'crewai'"**
- Run: `pip install -r requirements.txt`

**"OPENAI_API_KEY not found"**
- Create `.env` file with your API key

**"MCP server won't start"**
- Check Python 3.10+: `python --version`
- Activate virtual environment

**"Agents timeout"**
- Check internet connection
- Verify OpenAI API key is valid
- Try with simpler input

## 📚 Resources

- **MCP Docs**: https://modelcontextprotocol.io
- **CrewAI Docs**: https://docs.crewai.com
- **Python Async**: https://docs.python.org/3/library/asyncio.html

## 🎯 What Makes This Example Special

| Feature | Benefit |
|---------|---------|
| **Single Purpose** | Easy to understand |
| **Line-by-line Comments** | Learn as you read |
| **Why & How Explained** | Understand decisions |
| **Beginner-Friendly** | No advanced concepts |
| **Runnable** | See it work immediately |
| **Extendable** | Build on it! |

## 📝 Example Usage

```bash
# Start MCP server (terminal 1)
python mcp_server/server.py

# Run CrewAI crew (terminal 2)
python crewai_agents/main.py

# Input: Your messy task list
# Output: Organized action plan
```

See `examples/sample_output.md` for what the AI produces!

## 🎉 Next Steps

After mastering this example:

1. ✅ Try the real-estate example (more complex)
2. ✅ Build your own MCP + CrewAI system
3. ✅ Explore other MCP servers
4. ✅ Create custom agents
5. ✅ Share what you build!

---

**Ready to learn?** Start with `LEARNING_GUIDE.md`! 📖

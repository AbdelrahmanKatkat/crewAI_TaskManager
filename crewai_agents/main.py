#!/usr/bin/env python3
"""
TASK MANAGER - CREWAI MAIN PROGRAM
===================================

This is the main entry point that runs everything!

WHAT THIS FILE DOES:
-------------------
1. Connects to MCP server
2. Creates AI agents
3. Defines their tasks
4. Runs the crew
5. Shows you the result

WHY THIS DESIGN:
---------------
- Simple entry point
- Clear workflow
- Easy to modify
- Good for learning

HOW TO USE:
----------
python main.py

Then enter your messy task list!

LEARNING PATH:
-------------
1. Read the MCP server code first (mcp_server/server.py)
2. Understand the agents (agents.py)
3. Understand the tasks (tasks.py)
4. Read THIS file last
5. Run it and see the magic!
"""

# ============================================================================
# IMPORTS
# ============================================================================

import sys
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# WHY: Add parent directory to path
# HOW: So we can import from sibling directories
sys.path.append(str(Path(__file__).parent.parent))

from crewai import Crew, Process, Agent
from crewai_agents.agents import (
    create_organizer_agent,
    create_prioritizer_agent,
    create_writer_agent
)
from crewai_agents.tasks import (
    create_organize_task,
    create_prioritize_task,
    create_action_plan_task
)
from crewai_agents.tools import SimpleMCPClient
from crewai_agents.local_llm import create_local_llm


# ============================================================================
# MAIN FUNCTION
# ============================================================================

def main():
    """
    MAIN ENTRY POINT
    ===============
    
    WHY THIS FUNCTION:
    - Single place to run everything
    - Clear step-by-step flow
    - Easy error handling
    
    HOW IT WORKS:
    1. Get input from user
    2. Set up MCP connection
    3. Create agents
    4. Define tasks
    5. Assemble crew
    6. Run the workflow
    7. Show results
    """
    
    # ========================================================================
    # STEP 1: WELCOME & GET INPUT
    # ========================================================================
    
    print("=" * 70)
    print("🎯 TASK MANAGER - Powered by MCP + CrewAI")
    print("=" * 70)
    print()
    print("This system will:")
    print("  1. Organize your tasks into categories")
    print("  2. Prioritize them by importance")
    print("  3. Create a clear action plan")
    print()
    print("=" * 70)
    print()
    
    # WHY: Get user input
    # HOW: Multi-line input (they can paste a list)
    print("Enter your tasks (paste your todo list, ideas, or goals):")
    print("When done, press Ctrl+D (Unix) or Ctrl+Z then Enter (Windows)")
    print()
    
    try:
        # WHY: Read all input until EOF
        # HOW: sys.stdin.read() reads everything
        user_input = sys.stdin.read().strip()
    except KeyboardInterrupt:
        print("\n\nCancelled by user.")
        return
    
    # WHY: Validate input
    if not user_input:
        print("No input provided. Exiting.")
        return
    
    print()
    print("=" * 70)
    print("✅ Input received! Starting AI agents...")
    print("=" * 70)
    print()
    
    # ========================================================================
    # STEP 2: SET UP MCP CONNECTION
    # ========================================================================
    
    # WHY: Find the MCP server
    # HOW: Construct path relative to this file
    server_path = Path(__file__).parent.parent / "mcp_server" / "server.py"
    
    # WHY: Check if server exists
    if not server_path.exists():
        print(f"❌ Error: MCP server not found at {server_path}")
        return
    
    # WHY: Create MCP client
    # HOW: This handles communication with the server
    print(f"📡 Connecting to MCP server at: {server_path}")
    mcp_client = SimpleMCPClient(str(server_path))
    print("✅ MCP client initialized")
    print()
    
    # ========================================================================
    # STEP 2.5: SET UP LLM (Local or OpenAI)
    # ========================================================================
    
    llm_provider = os.getenv("LLM_PROVIDER", "local")
    
    print(f"🧠 Setting up LLM (Provider: {llm_provider})...")
    
    if llm_provider == "local":
        # Use local HuggingFace model
        llm = create_local_llm()
        print("✅ Local LLM initialized")
    else:
        # Use OpenAI (default CrewAI behavior)
        llm = None  # CrewAI will use OpenAI by default
        print("✅ Using OpenAI (requires OPENAI_API_KEY in .env)")
    
    print()
    
    # ========================================================================
    # STEP 3: CREATE AGENTS
    # ========================================================================
    
    print("🤖 Creating AI agents...")
    
    # WHY: Create specialized agents
    # HOW: Each has specific role and tools
    organizer = create_organizer_agent(mcp_client, llm)
    print("  ✓ Organizer agent created")
    
    prioritizer = create_prioritizer_agent(mcp_client, llm)
    print("  ✓ Prioritizer agent created")
    
    writer = create_writer_agent(llm)
    print("  ✓ Writer agent created")
    
    print("✅ All agents ready")
    print()
    
    # ========================================================================
    # STEP 4: DEFINE TASKS
    # ========================================================================
    
    print("📋 Defining tasks for agents...")
    
    # WHY: Tasks describe what agents should do
    # HOW: Each task goes to appropriate agent
    organize_task = create_organize_task(organizer, user_input)
    print("  ✓ Organize task defined")
    
    prioritize_task = create_prioritize_task(prioritizer)
    print("  ✓ Prioritize task defined")
    
    action_plan_task = create_action_plan_task(writer)
    print("  ✓ Action plan task defined")
    
    print("✅ All tasks defined")
    print()
    
    # ========================================================================
    # STEP 5: ASSEMBLE CREW
    # ========================================================================
    
    print("👥 Assembling the crew...")
    
    # WHY: Crew coordinates agents and tasks
    # HOW: Sequential process = tasks run in order
    crew = Crew(
        agents=[organizer, prioritizer, writer],  # WHO: The team members
        tasks=[organize_task, prioritize_task, action_plan_task],  # WHAT: The work
        process=Process.sequential, # HOW: One task after another
        verbose=True  # WHY: See what's happening (for learning!)
    )
    
    print("✅ Crew assembled and ready")
    print()
    
    # ========================================================================
    # STEP 6: RUN THE WORKFLOW
    # ========================================================================
    
    print("=" * 70)
    print("🚀 STARTING ANALYSIS...")
    print("=" * 70)
    print()
    print("This may take 1-2 minutes. The agents are:")
    print("  1. Organizing your tasks into categories")
    print("  2. Analyzing and prioritizing them")
    print("  3. Writing your action plan")
    print()
    print("Watch below to see the agents working!")
    print("=" * 70)
    print()
    
    try:
        # WHY: Run the crew!
        # HOW: crew.kickoff() starts the sequential workflow
        result = crew.kickoff()
        
        # ========================================================================
        # STEP 7: SHOW RESULTS
        # ========================================================================
        
        print()
        print("=" * 70)
        print("🎉 ANALYSIS COMPLETE!")
        print("=" * 70)
        print()
        print("Here's your personalized action plan:")
        print("=" * 70)
        print()
        print(result)
        print()
        print("=" * 70)
        print("✅ Done! Copy this plan and start accomplishing your goals!")
        print("=" * 70)
        
    except Exception as e:
        # WHY: Handle errors gracefully
        print()
        print("=" * 70)
        print("❌ ERROR OCCURRED")
        print("=" * 70)
        print(f"Error: {str(e)}")
        print()
        print("Troubleshooting tips:")
        print("  1. Make sure you have an OpenAI API key in .env")
        print("  2. Check internet connection")
        print("  3. Ensure MCP server is accessible")
        print("  4. Try with simpler input")
        print("=" * 70)


# ============================================================================
# ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    """
    WHY THIS BLOCK:
    - Only runs when script executed directly
    - Not when imported as module
    
    HOW IT WORKS:
    - Calls main() function
    - Handles Ctrl+C gracefully
    """
    
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Interrupted by user. Goodbye!")
        sys.exit(0)


# ============================================================================
# LEARNING NOTES
# ============================================================================

"""
HOW THE WHOLE SYSTEM WORKS:

1. YOU RUN: python main.py
   - This file starts
   
2. YOU ENTER: "learn Python, clean room, build app"
   - Stored as user_input
   
3. MCP CLIENT CREATED:
   - Connects to MCP server
   - Ready to call tools
   
4. AGENTS CREATED:
   - Organizer: Has add_task and list_tasks tools
   - Prioritizer: Has list_tasks tool
   - Writer: No tools (just writes)
   
5. TASKS CREATED:
   - Task 1: Organize input → Organizer agent
   - Task 2: Prioritize tasks → Prioritizer agent
   - Task 3: Write plan → Writer agent
   
6. CREW RUNS:
   
   Step 1 - Organizer Agent:
   - Reads: "learn Python, clean room, build app"
   - Thinks: "These are 3 separate tasks"
   - Calls: add_task("Learn Python", category="learning")
   - Calls: add_task("Clean room", category="personal")
   - Calls: add_task("Build app", category="project")
   - MCP server stores all 3 tasks
   
   Step 2 - Prioritizer Agent:
   - Calls: list_tasks() to see all tasks
   - Reads: 3 tasks from MCP server
   - Thinks: "App needs Python, so Python = HIGH"
   - Thinks: "Room can wait = LOW"
   - Outputs: Priority rankings
   
   Step 3 - Writer Agent:
   - Receives: Organized + prioritized task info
   - Creates: Beautiful markdown action plan
   - Formats: With headers, emojis, sections
   - Returns: Final document
   
7. YOU GET: Complete action plan!

THAT'S THE MAGIC:
- MCP = Provides capabilities (tools)
- CrewAI = Provides intelligence (agents)
- Together = Powerful system!

TRY THIS:
1. Run with different inputs
2. Modify agent prompts
3. Add a 4th agent
4. Change the workflow order
5. Add more MCP tools

The system is YOURS to experiment with!
"""

#!/usr/bin/env python3
"""
TASK MANAGER MCP SERVER
=======================

This is a simple MCP server that provides task management tools.

WHAT THIS FILE DOES:
-------------------
1. Creates an MCP server
2. Defines tools for managing tasks (add, list, complete)
3. Provides resources (productivity tips)
4. Stores tasks in memory (simple!)

WHY THIS DESIGN:
---------------
- Single file = easy to understand
- In-memory storage = simple (no database needed)
- Clear function names = self-documenting
- Type hints = automatic validation

HOW IT WORKS:
------------
1. Server starts and waits for requests
2. When tool is called, it runs the function
3. Data is stored in TASKS list
4. Results are returned to caller
"""

# ============================================================================
# IMPORTS - What we need and why
# ============================================================================

import asyncio  # WHY: For async/await (non-blocking I/O)
from datetime import datetime  # WHY: To timestamp when tasks are created
from typing import List, Dict, Any  # WHY: Type hints for better code

# MCP SDK imports
# WHY: These give us everything needed to create an MCP server
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Resource, TextContent

# ============================================================================
# DATA STORAGE - Where we keep tasks
# ============================================================================

# WHY: Use a simple list instead of database for learning
# HOW: Each task is a dictionary with id, title, description, etc.
TASKS: List[Dict[str, Any]] = []

# WHY: Counter to give each task a unique ID
# HOW: Increment this each time we add a task
TASK_ID_COUNTER = 1

# ============================================================================
# CREATE SERVER - Initialize MCP server
# ============================================================================

# WHY: This creates our MCP server instance
# HOW: Give it a name that describes what it does
server = Server("task-manager-server")


# ============================================================================
# TOOL: ADD TASK
# ============================================================================

@server.call_tool()
async def add_task(
    title: str,  # WHY: Every task needs a short title
    description: str = "",  # WHY: Optional details, default to empty string
    category: str = "general"  # WHY: Group related tasks, default to "general"
) -> list[TextContent]:
    """
    Add a new task to the task list.
    
    WHY THIS TOOL EXISTS:
    - Users need to store tasks
    - AI agents need to save user's ideas
    
    HOW IT WORKS:
    1. Takes task info as parameters
    2. Creates a task dictionary
    3. Adds unique ID and timestamp
    4. Stores in TASKS list
    5. Returns confirmation
    
    PARAMETERS:
    - title: What the task is (required)
    - description: More details (optional)
    - category: Type of task (optional, default: "general")
    
    RETURNS:
    - Text confirmation with task ID
    """
    
    # WHY: Use global to access module-level variable
    global TASK_ID_COUNTER
    
    # HOW: Create a dictionary to represent the task
    # WHY: Dictionary is flexible and easy to work with
    task = {
        "id": TASK_ID_COUNTER,  # Unique identifier
        "title": title,  # What to do
        "description": description,  # More details
        "category": category,  # What type of task
        "completed": False,  # Initially not done
        "created_at": datetime.now().isoformat()  # When it was created
    }
    
    # HOW: Add task to our list
    TASKS.append(task)
    
    # HOW: Increment counter for next task
    TASK_ID_COUNTER += 1
    
    # WHY: Return confirmation so caller knows it worked
    # HOW: Use TextContent to format the response
    return [
        TextContent(
            type="text",
            text=f"✅ Task added successfully!\n\nID: {task['id']}\nTitle: {task['title']}\nCategory: {task['category']}"
        )
    ]


# ============================================================================
# TOOL: LIST TASKS
# ============================================================================

@server.call_tool()
async def list_tasks(
    category: str = "all",  # WHY: Filter by category (optional)
    include_completed: bool = True  # WHY: Sometimes hide completed tasks
) -> list[TextContent]:
    """
    Get a list of all tasks.
    
    WHY THIS TOOL EXISTS:
    - Users need to see what tasks they have
    - AI agents need to read tasks to organize them
    
    HOW IT WORKS:
    1. Filters tasks by category if specified
    2. Optionally hides completed tasks
    3. Formats tasks as readable text
    4. Returns the list
    
    PARAMETERS:
    - category: Filter by category (default: "all" shows everything)
    - include_completed: Show completed tasks? (default: True)
    
    RETURNS:
    - Formatted list of tasks
    """
    
    # HOW: Start with all tasks
    filtered_tasks = TASKS
    
    # HOW: Filter by category if not "all"
    # WHY: Users might only want to see certain types of tasks
    if category != "all":
        filtered_tasks = [t for t in filtered_tasks if t["category"] == category]
    
    # HOW: Filter out completed if requested
    # WHY: Focus on what still needs to be done
    if not include_completed:
        filtered_tasks = [t for t in filtered_tasks if not t["completed"]]
    
    # WHY: Check if we have any tasks to show
    if not filtered_tasks:
        return [
            TextContent(
                type="text",
                text="No tasks found matching your criteria."
            )
        ]
    
    # HOW: Format tasks as readable text
    # WHY: Make it easy for humans and AI to read
    task_lines = ["📋 Your Tasks:\n"]
    
    for task in filtered_tasks:
        # WHY: Use checkmark for completed, box for pending
        status = "✅" if task["completed"] else "⬜"
        
        # HOW: Build a line for this task
        # WHY: Include all important info in one line
        line = f"{status} [{task['id']}] {task['title']}"
        
        if task["description"]:
            line += f"\n   📝 {task['description']}"
        
        line += f"\n   🏷️ {task['category']}\n"
        
        task_lines.append(line)
    
    # HOY: Join all lines into one text
    return [
        TextContent(
            type="text",
            text="\n".join(task_lines)
        )
    ]


# ============================================================================
# TOOL: COMPLETE TASK
# ============================================================================

@server.call_tool()
async def complete_task(task_id: int) -> list[TextContent]:
    """
    Mark a task as completed.
    
    WHY THIS TOOL EXISTS:
    - Users need to mark tasks as done
    - Tracking completion is motivating
    
    HOW IT WORKS:
    1. Finds task by ID
    2. Sets completed = True
    3. Returns confirmation
    
    PARAMETERS:
    - task_id: Which task to mark complete
    
    RETURNS:
    - Confirmation message
    """
    
    # HOW: Find the task with this ID
    # WHY: Use next() with default to handle "not found" case
    task = next((t for t in TASKS if t["id"] == task_id), None)
    
    # WHY: Check if task exists
    if task is None:
        return [
            TextContent(
                type="text",
                text=f"❌ Task with ID {task_id} not found."
            )
        ]
    
    # WHY: Check if already completed
    if task["completed"]:
        return [
            TextContent(
                type="text",
                text=f"ℹ️ Task '{task['title']}' was already completed."
            )
        ]
    
    # HOW: Mark as completed
    task["completed"] = True
    
    # WHY: Return celebratory message
    return [
        TextContent(
            type="text",
            text=f"🎉 Completed: {task['title']}\n\nGreat job!"
        )
    ]


# ============================================================================
# RESOURCE: LIST ALL RESOURCES
# ============================================================================

@server.list_resources()
async def list_resources() -> list[Resource]:
    """
    List available resources.
    
    WHY RESOURCES vs TOOLS:
    - Tools = Actions (add, complete)
    - Resources = Data (tips, lists)
    
    HOW IT WORKS:
    - Returns list of available resources
    - Each has a URI (unique identifier)
    
    RETURNS:
    - List of Resource objects
    """
    
    return [
        Resource(
            uri="tips://productivity",
            name="Productivity Tips",
            description="Helpful tips for staying productive",
            mimeType="text/plain"
        ),
        Resource(
            uri="tips://prioritization",
            name="Prioritization Tips",
            description="How to prioritize your tasks effectively",
            mimeType="text/plain"
        )
    ]


# ============================================================================
# RESOURCE: READ RESOURCES
# ============================================================================

@server.read_resource()
async def read_resource(uri: str) -> str:
    """
    Read a resource by its URI.
    
    WHY THIS IS SEPARATE FROM TOOLS:
    - Resources are static/semi-static data
    - Tools perform actions
    - Different mental model
    
    HOW IT WORKS:
    - Takes URI as input
    - Returns resource content as text
    
    PARAMETERS:
    - uri: Which resource to read
    
    RETURNS:
    - Resource content as string
    """
    
    # WHY: Use if/elif to route to different resources
    if uri == "tips://productivity":
        return """🎯 Productivity Tips

1. Start with the hardest task
   WHY: When you have the most energy
   
2. Break big tasks into small steps
   WHY: Less overwhelming, easier to start
   
3. Use the 2-minute rule
   WHY: If it takes <2 min, do it now
   
4. Set specific deadlines
   WHY: Creates urgency and focus
   
5. Take regular breaks
   WHY: Prevents burnout, improves focus
   
6. Single-tasking > Multi-tasking
   WHY: Better quality, faster completion
"""
    
    elif uri == "tips://prioritization":
        return """📊 Prioritization Tips

Use the Eisenhower Matrix:

URGENT & IMPORTANT
- Do these first
- Example: Deadlines, emergencies

NOT URGENT but IMPORTANT  
- Schedule these
- Example: Learning, planning

URGENT but NOT IMPORTANT
- Delegate if possible
- Example: Interruptions

NEITHER URGENT nor IMPORTANT
- Eliminate these
- Example: Time wasters

Remember:
- Important ≠ Urgent
- Focus on what moves you forward
- Say no to low-value work
"""
    
    else:
        # WHY: Raise error for unknown resources
        raise ValueError(f"Unknown resource: {uri}")


# ============================================================================
# MAIN - Start the server
# ============================================================================

async def main():
    """
    Main entry point - runs the MCP server.
    
    WHY ASYNC:
    - MCP uses async I/O for efficiency
    - Can handle multiple requests without blocking
    
    HOW IT WORKS:
    - Creates stdio transport (standard in/out)
    - Connects server to transport
    - Runs forever until stopped
    """
    
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options()
        )


# ============================================================================
# ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    """
    WHY THIS BLOCK:
    - Only runs when script is executed directly
    - Not when imported as a module
    
    HOW IT WORKS:
    - Prints startup message to stderr (not stdout!)
    - Runs the async main function
    """
    
    import sys
    
    # WHY: Print to stderr so it doesn't interfere with MCP protocol (on stdout)
    print("✅ Task Manager MCP Server is running!", file=sys.stderr)
    print("📋 Provides tools:", file=sys.stderr)
    print("   - add_task: Add a new task", file=sys.stderr)
    print("   - list_tasks: View all tasks", file=sys.stderr)
    print("   - complete_task: Mark task as done", file=sys.stderr)
    print("📚 Provides resources:", file=sys.stderr)
    print("   - tips://productivity: Productivity tips", file=sys.stderr)
    print("   - tips://prioritization: Prioritization tips", file=sys.stderr)
    print("", file=sys.stderr)
    
    # HOW: Run the async main function
    asyncio.run(main())

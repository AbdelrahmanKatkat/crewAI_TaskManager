"""
MCP TOOL WRAPPERS FOR CREWAI
============================

This file wraps MCP tools so CrewAI agents can use them.

WHY THIS FILE EXISTS:
--------------------
- MCP tools and CrewAI tools are different formats
- We need to "translate" between them
- This wrapper bridges the gap

HOW IT WORKS:
------------
1. MCP server provides tools via JSON-RPC
2. We create CrewAI tool classes
3. Each class calls the corresponding MCP tool
4. CrewAI agents use these classes

LEARNING NOTE:
-------------
This is the "glue" that connects MCP and CrewAI!
"""

import json
import subprocess
from typing import Type
from pydantic import BaseModel, Field
from crewai.tools import BaseTool


class AddTaskInput(BaseModel):
    """
    SCHEMA: What add_task needs as input
    
    WHY PYDANTIC:
    - Validates inputs automatically
    - Provides clear error messages
    - Works seamlessly with CrewAI
    
    HOW IT WORKS:
    - Define field types
    - Add descriptions for AI
    - CrewAI uses this to understand the tool
    """
    title: str = Field(..., description="The task title (what to do)")
    description: str = Field(default="", description="Optional task details")
    category: str = Field(default="general", description="Task category (work, personal, learning, etc.)")


class AddTaskTool(BaseTool):
    """
    TOOL: Add Task to MCP Server
    =============================
    
    WHY THIS TOOL:
    - CrewAI agents need to store tasks
    - MCP server manages task storage
    - This tool connects them
    
    HOW IT WORKS:
    1. Agent decides to add a task
    2. CrewAI calls this tool with parameters
    3. Tool calls MCP server via subprocess
    4. MCP server stores the task
    5. Result is returned to agent
    
    LEARNING NOTE:
    - This is a WRAPPER, not the actual implementation
    - Real work happens in MCP server
    - This just makes it usable by CrewAI
    """
    
    name: str = "add_task"
    description: str = "Add a new task to the task list. Use this to store tasks you've organized."
    args_schema: Type[BaseModel] = AddTaskInput
    
    def __init__(self, mcp_client):
        """
        WHY __init__:
        - Store ref

erence to MCP client
        - Needed to make the actual calls
        
        PARAMETERS:
        - mcp_client: The MCP communication handler
        """
        super().__init__()
        self.mcp_client = mcp_client
    
    def _run(self, title: str, description: str = "", category: str = "general") -> str:
        """
        EXECUTE: Actually run the tool
        
        WHY THIS METHOD:
        - CrewAI calls _run() when tool is used
        - We handle the MCP communication here
        
        HOW IT WORKS:
        1. Build arguments dictionary
        2. Call MCP tool via client
        3. Return result
        
        RETURNS:
        - String result from MCP server
        """
        
        # HOW: Create arguments for MCP tool
        args = {
            "title": title,
            "description": description,
            "category": category
        }
        
        # WHY: Call MCP tool and get result
        # HOW: mcp_client handles JSON-RPC communication
        result = self.mcp_client.call_tool("add_task", args)
        
        # WHY: Return as string (CrewAI expects string)
        return result


class ListTasksInput(BaseModel):
    """
    SCHEMA: What list_tasks needs as input
    
    WHY OPTIONAL FIELDS:
    - Sometimes want all tasks
    - Sometimes want filtered view
    - Flexibility is useful
    """
    category: str = Field(default="all", description="Filter by category (default: 'all')")
    include_completed: bool = Field(default=True, description="Include completed tasks? (default: True)")


class ListTasksTool(BaseTool):
    """
    TOOL: List Tasks from MCP Server
    ================================
    
    WHY THIS TOOL:
    - Agents need to read existing tasks
    - See what's already been organized
    - Make decisions based on task list
    
    HOW IT WORKS:
    - Similar to AddTaskTool
    - Calls list_tasks on MCP server
    - Returns formatted task list
    """
    
    name: str = "list_tasks"
    description: str = "Get a list of all tasks. Use this to see what tasks exist and their status."
    args_schema: Type[BaseModel] = ListTasksInput
    
    def __init__(self, mcp_client):
        super().__init__()
        self.mcp_client = mcp_client
    
    def _run(self, category: str = "all", include_completed: bool = True) -> str:
        """
        EXECUTE: Get task list
        
        WHY PARAMETERS:
        - category: Focus on specific type if needed
        - include_completed: Sometimes only want pending tasks
        """
        
        args = {
            "category": category,
            "include_completed": include_completed
        }
        
        result = self.mcp_client.call_tool("list_tasks", args)
        return result


class CompleteTaskInput(BaseModel):
    """
    SCHEMA: What complete_task needs
    
    WHY SIMPLE:
    - Only need task ID
    - Straightforward operation
    """
    task_id: int = Field(..., description="The ID of the task to mark as complete")


class CompleteTaskTool(BaseTool):
    """
    TOOL: Mark Task as Complete
    ===========================
    
    WHY THIS TOOL:
    - Users complete tasks
    - Need to track progress
    - Motivating to mark things done!
    
    HOW IT WORKS:
    - Takes task ID
    - Calls MCP server
    - Server marks task as completed
    """
    
    name: str = "complete_task"
    description: str = "Mark a task as completed. Use this when a task is done."
    args_schema: Type[BaseModel] = CompleteTaskInput
    
    def __init__(self, mcp_client):
        super().__init__()
        self.mcp_client = mcp_client
    
    def _run(self, task_id: int) -> str:
        """
        EXECUTE: Complete a task
        
        WHY SIMPLE:
        - Just pass the ID
        - Server handles the rest
        """
        
        args = {"task_id": task_id}
        result = self.mcp_client.call_tool("complete_task", args)
        return result


# ============================================================================
# MCP CLIENT - Handles communication with MCP server
# ============================================================================

class SimpleMCPClient:
    """
    MCP CLIENT: Communicates with MCP Server
    ========================================
    
    WHY THIS CLASS:
    - Tools need to call MCP server
    - Need consistent way to communicate
    - Handles JSON-RPC protocol
    
    HOW IT WORKS:
    - Calls MCP server as subprocess
    - Sends JSON-RPC requests
    - Receives and parses responses
    
    LEARNING NOTE:
    - This is simplified for learning!
    - Production would use proper MCP client library
    - But this shows the concept clearly
    """
    
    def __init__(self, server_path: str):
        """
        WHY __init__:
        - Store path to MCP server
        - Will spawn server when needed
        
        PARAMETERS:
        - server_path: Path to server.py file
        """
        self.server_path = server_path
        self.request_id = 0
    
    def call_tool(self, tool_name: str, arguments: dict) -> str:
        """
        CALL MCP TOOL
        
        WHY THIS METHOD:
        - Single entry point for all tool calls
        - Handles JSON-RPC format
        - Returns clean results
        
        HOW IT WORKS:
        1. Format as JSON-RPC request
        2. Start MCP server subprocess
        3. Send request to stdin
        4. Read response from stdout
        5. Parse and return result
        
        PARAMETERS:
        - tool_name: Which tool to call
        - arguments: Tool parameters
        
        RETURNS:
        - Tool result as string
        """
        
        # HOW: Build JSON-RPC request
        # WHY: MCP uses JSON-RPC 2.0 protocol
        self.request_id += 1
        request = {
            "jsonrpc": "2.0",
            "id": self.request_id,
            "method": "tools/call",
            "params": {
                "name": tool_name,
                "arguments": arguments
            }
        }
        
        try:
            # HOW: Start MCP server as subprocess
            # WHY: Server runs when needed, stops after
            process = subprocess.Popen(
                ["python", self.server_path],
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            
            # HOW: Send request as JSON
            request_json = json.dumps(request) + "\n"
            stdout, stderr = process.communicate(input=request_json, timeout=10)
            
            # HOW: Parse response
            # WHY: Extract actual result from JSON-RPC wrapper
            for line in stdout.split('\n'):
                if line.strip():
                    try:
                        response = json.loads(line)
                        if 'result' in response:
                            # Extract text from content
                            if 'content' in response['result']:
                                for content in response['result']['content']:
                                    if content.get('type') == 'text':
                                        return content['text']
                            return str(response['result'])
                    except json.JSONDecodeError:
                        continue
            
            return "No response from MCP server"
            
        except subprocess.TimeoutExpired:
            process.kill()
            return "Tool call timed out"
        except Exception as e:
            return f"Error calling tool: {str(e)}"

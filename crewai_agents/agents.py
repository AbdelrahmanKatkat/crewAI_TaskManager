"""
CREWAI AGENTS - The AI Workers
================================

This file defines the AI agents that use the MCP tools.

WHAT ARE AGENTS?
---------------
- Agents are AI workers with specific roles
- Each agent has expertise in one area
- Agents work together to solve problems

WHY MULTIPLE AGENTS?
-------------------
- Better quality: Specialization > Generalization
- Clear workflow: Each step has a clear purpose
- Easier to debug: Problems isolated to specific agents

HOW THEY WORK TOGETHER:
-----------------------
1. Organizer: Groups tasks into categories
2. Prioritizer: Ranks tasks by importance
3. Writer: Creates final action plan

LEARNING NOTE:
-------------
Read this file AFTER understanding the MCP server!
"""

from crewai import Agent
from .tools import (
    AddTaskTool,
    ListTasksTool,
    CompleteTaskTool
)


def create_organizer_agent(mcp_tools, llm=None) -> Agent:
    """
    AGENT 1: TASK ORGANIZER
    =======================
    
    WHY THIS AGENT EXISTS:
    - Messy input needs structure
    - Similar tasks should be grouped
    - Categories make things clearer
    
    WHAT IT DOES:
    1. Reads user's task list
    2. Groups similar tasks together
    3. Assigns categories (work, personal, learning, etc.)
    4. Uses add_task tool to store categorized tasks
    
    WHY A SEPARATE AGENT:
    - Organizing is a specific skill
    - Focus on one thing = better results
    - Can be improved independently
    
    HOW TO USE IT:
    - This agent goes FIRST in the workflow
    - It sets up clean data for other agents
    """
    
    agent_params = {
        # ROLE: What is this agent's job?
        # WHY: Clear identity helps the AI focus
        'role': 'Task Organizer',
        
        # GOAL: What should this agent achieve?
        # WHY: Gives the AI a clear target
        'goal': 'Categorize and structure tasks in a logical, helpful way',
        
        # BACKSTORY: Who is this agent?
        # WHY: Personality helps AI make consistent decisions
        'backstory': """You are a professional organizer who helps people 
        structure their tasks and projects. You have a talent for seeing 
        patterns and grouping related items together. You believe that 
        good organization is the foundation of productivity.""",
        
        # TOOLS: What can this agent use?
        # WHY: Give agents ONLY the tools they need
        # HOW: We give all tools because it needs to read AND write tasks
        'tools': [
            AddTaskTool(mcp_tools),  # To store organized tasks
            ListTasksTool(mcp_tools)  # To see what tasks exist
        ],
        
        # VERBOSE: Should it print what it's doing?
        # WHY: True for learning (see the process), False for production
        'verbose': True,
        
        # ALLOW_DELEGATION: Can it ask other agents for help?
        # WHY: False keeps workflow simple and predictable
        'allow_delegation': False
    }
    
    # Add LLM if provided (for local models)
    if llm is not None:
        agent_params['llm'] = llm
    
    return Agent(**agent_params)


def create_prioritizer_agent(mcp_tools, llm=None) -> Agent:
    """
    AGENT 2: TASK PRIORITIZER
    =========================
    
    WHY THIS AGENT EXISTS:
    - Not all tasks are equally important
    - Needs to rank by urgency and impact
    - Helps user focus on what matters
    
    WHAT IT DOES:
    1. Reads organized tasks
    2. Analyzes importance and urgency
    3. Ranks tasks (high/medium/low priority)
    4. Updates task categories with priority info
    
    WHY AFTER ORGANIZER:
    - Builds on organized data
    - Easier to prioritize clean categories
    - Sequential workflow makes sense
    
    HOW TO USE IT:
    - This agent goes SECOND
    - Relies on organizer's output
    """
    
    agent_params = {
        'role': 'Task Prioritizer',
        'goal': 'Analyze tasks and rank them by importance and urgency',
        'backstory': """You are a productivity expert who specializes in 
        prioritization. You understand the difference between urgent and 
        important, and you help people focus on what truly matters. You 
        use frameworks like the Eisenhower Matrix to make smart decisions.""",
        # TOOLS: Only needs to read tasks (organizer already added them)
        'tools': [
            ListTasksTool(mcp_tools)  # To see tasks and prioritize them
        ],
        'verbose': True,
        'allow_delegation': False
    }
    
    if llm is not None:
        agent_params['llm'] = llm
    
    return Agent(**agent_params)


def create_writer_agent(llm=None) -> Agent:
    """
    AGENT 3: ACTION PLAN WRITER
    ===========================
    
    WHY THIS AGENT EXISTS:
    - Raw data isn't enough
    - Needs to be presented clearly
    - Actionable format motivates users
    
    WHAT IT DOES:
    1. Takes prioritized tasks
    2. Creates formatted action plan
    3. Adds helpful context and suggestions
    4. Outputs markdown document
    
    WHY LAST:
    - Synthesizes all previous work
    - Presents final product to user
    - No tools needed (just writing)
    
    HOW TO USE IT:
    - This agent goes THIRD (last)
    - Produces final output
    """
    
    agent_params = {
        'role': 'Action Plan Writer',
        'goal': 'Create clear, motivating action plans that help people get things done',
        'backstory': """You are a professional writer who specializes in 
        action plans and productivity documents. You know how to present 
        information in a way that's clear, motivating, and easy to follow. 
        You believe that a good plan is the first step to success.""",
        # TOOLS: Doesn't need MCP tools - just synthesizes previous agents' work
        # WHY: Writing is the last step, uses data from previous agents
        'tools': [],
        'verbose': True,
        'allow_delegation': False
    }
    
    if llm is not None:
        agent_params['llm'] = llm
    
    return Agent(**agent_params)

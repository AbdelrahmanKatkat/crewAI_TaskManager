"""
CREWAI TASKS - What the agents actually do
==========================================

This file defines the TASKS that agents perform.

WHY TASKS vs AGENTS:
-------------------
- Agents = WHO (the worker)
- Tasks = WHAT (the work)
- Separating them = clear, reusable

HOW TASKS WORK:
--------------
- Each task has a description (what to do)
- Each task is assigned to an agent (who does it)
- Tasks run in sequence (one after another)
- Each task builds on the previous

LEARNING NOTE:
-------------
Tasks are the actual instructions for agents!
"""

from crewai import Task


def create_organize_task(agent, user_input: str) -> Task:
    """
    TASK 1: ORGANIZE RAW INPUT
    ==========================
    
    WHY THIS TASK:
    - User gives messy, unstructured  input
    - Need to turn chaos into order
    - Foundation for everything else
    
    WHAT IT DOES:
    1. Takes user's raw task list
    2. Identifies individual tasks
    3. Assigns categories
    4. Uses add_task tool to store them
    
    WHO DOES IT:
    - Organizer agent (specialized in categorization)
    
    WHEN IT RUNS:
    - FIRST in the sequence
    - Nothing depends on this working first
    
    INPUT:
    - user_input: Raw text from user
    
    OUTPUT:
    - Organized tasks stored in MCP server
    """
    
    return Task(
        # DESCRIPTION: Clear instructions for the agent
        # WHY: The more specific, the better the result
        # HOW: Include examples and expectations
        description=f"""
        Take the user's input and organize it into clear, actionable tasks.
        
        USER INPUT:
        {user_input}
        
        YOUR JOB:
        1. Identify each separate task in the input
        2. Write clear, specific task titles (use action verbs!)
        3. Add helpful descriptions where needed
        4. Assign appropriate categories:
           - work: Job-related tasks
           - personal: Home, health, errands
           - learning: Study, courses, skill development
           - project: Longer-term initiatives
           - general: Everything else
        
        5. Use the add_task tool to store each task
        
        EXAMPLE:
        Input: "learn python and clean room"
        You should create:
        - Task 1: "Learn Python basics"
          Description: "Start with fundamentals"
          Category: "learning"
        - Task 2: "Clean bedroom"
          Description: "Tidy up and organize"
          Category: "personal"
        
        REMEMBER:
        - One task = one action
        - Be specific but concise
        - Use categories consistently
        """,
        
        # AGENT: Who does this task
        # WHY: Match task to agent expertise
        agent=agent,
        
        # EXPECTED_OUTPUT: What we want back
        # WHY: Clear expectations = better results
        # HOW: Be specific about format and content
        expected_output="""
        A confirmation that all tasks have been added to the system,
        including:
        - Number of tasks created
        - Categories used
        - Brief summary of what was organized
        """
    )


def create_prioritize_task(agent) -> Task:
    """
    TASK 2: PRIORITIZE TASKS
    ========================
    
    WHY THIS TASK:
    - Not all tasks are equal
    - Need to know what to do first
    - Focus user's attention
    
    WHAT IT DOES:
    1. Reads all tasks from MCP server
    2. Analyzes importance and urgency
    3. Ranks them (high/medium/low)
    4. Considers dependencies
    
    WHO DOES IT:
    - Prioritizer agent (expert in decision-making)
    
    WHEN IT RUNS:
    - SECOND in sequence
    - Depends on organized tasks from Task 1
    """
    
    return Task(
        description="""
        Read all the tasks that were organized and prioritize them.
        
        YOUR JOB:
        1. Use list_tasks tool to see all tasks
        2. Analyze each task for:
           - Urgency: How time-sensitive is it?
           - Importance: How much does it matter?
           - Dependencies: Does it unblock other tasks?
           - Difficulty: How long will it take?
        
        3. Classify each task:
           - HIGH: Urgent AND important (do first!)
           - MEDIUM: Important but not urgent (schedule these)
           - LOW: Neither urgent nor important (do if time permits)
        
        4. Consider the Eisenhower Matrix:
           - Urgent + Important = HIGH priority
           - Important + Not Urgent = MEDIUM priority
           - Urgent + Not Important = MEDIUM priority (or delegate)
           - Neither = LOW priority
        
        5. Think about dependencies:
           - If Task B needs Task A done first → Task A is higher priority
           - Learning tasks often unblock project tasks
        
        EXAMPLE REASONING:
        - "Learn Python" = HIGH if it blocks "Build app"
        - "Clean room" = LOW if no deadline
        - "Finish work report due tomorrow" = HIGH (urgent deadline)
        
        PROVIDE:
        - Clear prioritization for each task
        - Reasoning for your decisions
        - Suggested order to tackle them
        """,
        
        agent=agent,
        
        expected_output="""
        A prioritized analysis of all tasks including:
        - Each task categorized as HIGH/MEDIUM/LOW priority
        - Clear reasoning for each priority level
        - Recommended order to tackle tasks
        - Any dependencies or blocking relationships identified
        """
    )


def create_action_plan_task(agent) -> Task:
    """
    TASK 3: WRITE ACTION PLAN
    =========================
    
    WHY THIS TASK:
    - Raw data isn't actionable
    - Need clear, motivating format
    - User needs to know "what now?"
    
    WHAT IT DOES:
    1. Takes organized, prioritized tasks
    2. Creates formatted markdown document
    3. Adds context and suggestions
    4. Makes it actionable and motivating
    
    WHO DOES IT:
    - Writer agent (specialized in communication)
    
    WHEN IT RUNS:
    - THIRD (last) in sequence
    - Synthesizes all previous work
    - Produces final output for user
    """
    
    return Task(
        description="""
        Create a comprehensive action plan based on the organized and prioritized tasks.
        
        YOUR JOB:
        Take all the work from the previous agents and create a beautiful,
        actionable document that the user will love to follow.
        
        YOUR ACTION PLAN SHOULD INCLUDE:
        
        1. EXECUTIVE SUMMARY
           - How many tasks total
           - Breakdown by category
           - Estimated time commitment
           - Key priorities highlighted
        
        2. HIGH PRIORITY SECTION
           - List high-priority tasks first
           - For each: title, description, why it's important
           - Suggested time blocks
           - Tips for getting started
        
        3. MEDIUM PRIORITY SECTION
           - Medium-priority tasks
           - When to tackle these (after high priority)
           - How they fit into the bigger picture
        
        4. LOW PRIORITY SECTION
           - Low-priority tasks
           - Can be done "when you have time"
           - Don't stress about these
        
        5. RECOMMENDED SCHEDULE
           - Suggest a realistic daily/weekly schedule
           - Account for energy levels (hard tasks when fresh)
           - Include breaks and buffer time
        
        6. SUCCESS TIPS
           - General productivity advice
           - Specific tips for these tasks
           - Motivation and encouragement
        
        FORMAT:
        - Use clear markdown headers (##, ###)
        - Use emojis for visual appeal (✅, 🎯, 📅, etc.)
        - Use bullet points and numbered lists
        - Keep language friendly and encouraging
        - Make it scannable (user should quickly see what to do)
        
        TONE:
        - Helpful and supportive
        - Realistic (don't overpromise)
        - Motivating (help them feel they can do this)
        - Professional but friendly
        
        REMEMBER:
        - This is what the user sees!
        - Make it valuable and actionable
        - Good formatting = more likely to follow through
        """,
        
        agent=agent,
        
        expected_output="""
        A comprehensive, well-formatted action plan in markdown that includes:
        - Executive summary
        - Tasks organized by priority level
        - Realistic schedule and time estimates
        - Helpful tips and motivation
        - Clear next steps
        
        The plan should be:
        - Easy to scan and understand
        - Motivating to follow
        - Actionable (user knows exactly what to do)
        - Well-formatted with markdown
        """
    )


# ============================================================================
# LEARNING NOTES ABOUT TASKS
# ============================================================================

"""
WHY SEPARATE TASKS FROM AGENTS?

REUSABILITY:
- Same agent can do different tasks
- Same task can be done by different agents
- Mix and match as needed

CLARITY:
- Task = WHAT to do (crystal clear instructions)
- Agent = WHO does it (expertise and tools)
- Separation = easier to understand and modify

DEBUGGING:
- If something goes wrong, easy to identify which task failed
- Can test tasks independently
- Can improve one task without affecting others

FLEXIBILITY:
- Easy to add new tasks
- Easy to reorder tasks
- Easy to make tasks optional

EXAMPLE WORKFLOW:
1. User: "I need to learn Python, build an app, and organize my room"
2. Task 1 (Organizer): Breaks it into 3 tasks, categorizes
3. Task 2 (Prioritizer): Ranks them (Learn Python = HIGH, Build app = MEDIUM, Clean = LOW)
4. Task 3 (Writer): Creates beautiful action plan

RESULT:
Clear, prioritized action plan the user can follow immediately!

TRY THIS:
- Modify task descriptions
- Change expected outputs
- Add a new task (e.g., "estimate time for each task")
- See how it changes the results!
"""

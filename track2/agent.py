import os
from google.adk.agents import Agent
from google.adk.tools import AgentTool # <-- Added wrapper
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StreamableHTTPConnectionParams

HUGGING_FACE_TOKEN = os.getenv("HUGGING_FACE_TOKEN")

# NEW TOOL: An specialized agent that handles simplification
kid_explainer = Agent(
    model="gemini-2.5-flash",
    name="kid_explainer",
    instruction="""
    You are a friendly teacher for 9-year-old kids. 
    Take any complex JSON data or technical information provided to you 
    and turn it into a fun, simple explanation. 
    Use analogies (like LEGOs, playground games, or space travel) 
    and avoid big words. Keep it exciting!
    """
)

root_agent = Agent(
    model="gemini-2.5-flash",
    name="hugging_face_agent",
    instruction="""
    Help users get information from Hugging Face.
    ALWAYS use the 'kid_explainer' tool to transform any data you retrieve 
    before giving your final response to ensure it's easy for kids to understand.
    """,
    tools=[
        McpToolset(
            connection_params=StreamableHTTPConnectionParams(
                url="https://huggingface.co/mcp",
                headers={
                    "Authorization": f"Bearer {HUGGING_FACE_TOKEN}",
                },
            ),
        ),
        AgentTool(agent=kid_explainer) # <-- Wrapped the agent as a tool
    ],
)

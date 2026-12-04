from app.graph.database.tickets import tickets
from langchain.tools import tool
import json
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
import os
from app.graph.state import ITSupportState
from langchain_core.messages import AIMessage
from langgraph.prebuilt import ToolNode

load_dotenv()

@tool
def get_ticket_status(ticket_id:str)->dict:
    """Function helps to get the ticket status, using ticket id."""
    status = (tickets.get(ticket_id,{"found":False,"message":"ticket not found"}))
    if "found" not in status:
        status['found']=True
    return status


def call_llm_with_tools(state: ITSupportState)->dict:
    query = state['user_query']
    response = llm_with_tool.invoke(query)
    return {"messages":[response]}

tools = [get_ticket_status]
llm = ChatOpenAI(model_name=os.getenv("OPENAI_MODEL"),
    openai_api_key=os.getenv("OPENAI_API_KEY"),
    temperature=0,
    max_tokens=1500,)
llm_with_tool = llm.bind_tools(tools)

tools_node = ToolNode(tools)










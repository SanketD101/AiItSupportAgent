# from app.graph.tools import llm_with_tool
# from app.graph.tools import call_llm_with_tools,tools_node
# from importlib.metadata import version
# import langgraph
# import langchain
# import langchain_core
# import langchain_openai

# print("LangGraph:", version("langgraph"))
# print("LangChain:", langchain.__version__)
# print("LangChain Core:", langchain_core.__version__)
# print("LangChain OpenAI:", langchain_openai.__version__)

# # print(get_ticket_status("INC1025"))
# # print(type(tools_node))
# # result = call_llm_with_tools({"user_query":"status of tocket no INC1025"})
# # print(result["messages"][0].tool_calls)

# # tool_result=tools_node.invoke(result)

# # print(tool_result)


# from langgraph.prebuilt import ToolNode
# from langchain.tools import tool
# import inspect

# @tool
# def test_tool(name: str) -> str:
#     """Return a greeting."""
#     return f"Hello {name}"

# node = ToolNode([test_tool])

# print("Node config specs:", node.config_specs)
# print(inspect.signature(node.invoke))
# print(inspect.getfile(ToolNode))
# # print("Node config:", node.config)
# print("Node config specs:", node.config_specs)
# print("Node name:", node.name)

# print("Node attributes:")
# print(node.__dict__.keys())

from app.graph.tools import get_ticket_status, call_llm_with_tools, tools_node,llm
from langgraph.runtime import Runtime

result = call_llm_with_tools({"user_query":"status of ticket no INC1025"})
# print(result["messages"])

result_tools=tools_node.invoke(result,runtime = Runtime())
# print(result_tools['messages'])
messages = result['messages'] + result_tools['messages']
# print(messages)

llmresult = llm.invoke(messages)
print(llmresult.content)

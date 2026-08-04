from langchain_openai import ChatOpenAI
from langchain_capsolver import get_langchain_tools
from langgraph.prebuilt import create_react_agent

model = ChatOpenAI(model="gpt-4.1-mini")
agent = create_react_agent(model, get_langchain_tools())
result = agent.invoke({"messages": [{"role": "user", "content": "Check my CapSolver balance."}]})
print(result)

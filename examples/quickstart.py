import argparse
import asyncio
import os
from types import SimpleNamespace

from langchain.agents import create_agent
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_mcp_adapters.tools import load_mcp_tools

from label_flow import account_balance, matches_label, new_request, pick_label, read_label, required, server_params


class Adapter:
    """Read the structured MCP result from a LangChain tool message."""
    def __init__(self, tools):
        self.tools = {item.name: item for item in tools}

    async def call_tool(self, name, args):
        message = await self.tools[name].ainvoke(
            {"type": "tool_call", "name": name, "id": new_request(), "args": args}
        )
        return SimpleNamespace(structured_content=(message.artifact or {}).get("structured_content", {}),
                               is_error=message.status == "error")


async def main(recognize=False):
    _, model = required("OPENAI_API_KEY", "OPENAI_MODEL")
    client = MultiServerMCPClient({"inventory": {"transport": "stdio", **server_params()}})
    async with client.session("inventory") as session:
        adapter = Adapter(await load_mcp_tools(session))
        sample, request_id = pick_label(), new_request()
        record = None
        lock = asyncio.Lock()
        balance = None

        @tool
        async def read_inventory_label() -> str:
            """Read the bundled inventory label selected for this run."""
            nonlocal record
            async with lock:
                if record is None:
                    schema = await adapter.call_tool("get_task_schema", {"task_type": "ImageToTextTask"})
                    if not schema.structured_content.get("ok"):
                        raise RuntimeError("Could not load the image-to-text schema.")
                    record = await read_label(adapter, sample, request_id)
            return record["text"]

        @tool
        async def get_capsolver_balance() -> str:
            """Read the CapSolver account balance."""
            nonlocal balance
            balance = await account_balance(adapter)
            return str(balance)

        agent = create_agent(model=ChatOpenAI(model=model, timeout=60, max_retries=0),
                             tools=[read_inventory_label if recognize else get_capsolver_balance])
        prompt = ("Call read_inventory_label and report the returned text." if recognize else
                  os.getenv("DEMO_PROMPT", "Call get_capsolver_balance and summarize the result."))
        result = await agent.ainvoke({"messages": [{"role": "user", "content": prompt}]},
                                     config={"recursion_limit": 10})
        if recognize:
            answer = str(result["messages"][-1].content).casefold()
            if not record or not matches_label(record["text"], sample) or sample.stem.casefold() not in answer:
                raise RuntimeError("The agent did not report the recognized inventory label.")
            print("State:", record["state"], "execution_mode:", record["execution_mode"], "Text:", record["text"])
        else:
            if balance is None:
                raise RuntimeError("The agent did not call the balance tool.")
            print("CapSolver balance:", balance)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--read-label", action="store_true", help="Submit one bundled label for live recognition.")
    asyncio.run(main(parser.parse_args().read_label))

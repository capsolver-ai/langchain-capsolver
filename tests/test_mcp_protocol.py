import sys
import unittest
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


class MCPProtocolTests(unittest.IsolatedAsyncioTestCase):
    async def test_stdio_server_and_inventory_schema(self):
        params = StdioServerParameters(command=sys.executable, args=["-m", "capsolver_mcp", "--offline"])
        async with stdio_client(params) as streams, ClientSession(*streams) as client:
            await client.initialize()
            names = {tool.name for tool in (await client.list_tools()).tools}
            self.assertTrue({"get_task_schema", "create_task", "get_account_balance"} <= names)
            result = await client.call_tool("get_task_schema", {"task_type": "ImageToTextTask"})
            self.assertTrue(result.structuredContent["ok"])

    def test_bundled_samples(self):
        images = sorted((Path(__file__).resolve().parents[1] / "examples" / "samples").glob("*.png"))
        self.assertEqual([image.stem for image in images], ["Folder", "Paper", "Pencil"])
        for image in images:
            self.assertTrue(image.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"))

import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import AsyncMock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from label_flow import SAMPLES, read_label


class TaskWaitTests(unittest.IsolatedAsyncioTestCase):
    async def test_failed_wait_preserves_task_id_without_resubmitting(self):
        task_id = "existing-task"
        pending = SimpleNamespace(structured_content={
            "ok": True, "execution_mode": "provider", "state": "processing", "task_id": task_id,
        })
        rejected = SimpleNamespace(structured_content={"ok": False, "error": {"code": "WAIT_TIMEOUT"}})
        for failure, reason in ((rejected, "WAIT_TIMEOUT"), (TimeoutError(), "TimeoutError")):
            with self.subTest(reason=reason):
                client = SimpleNamespace(call_tool=AsyncMock(side_effect=[pending, failure]))
                with self.assertRaises(RuntimeError) as error:
                    await read_label(client, SAMPLES / "Folder.png", "test-request")
                self.assertIn(task_id, str(error.exception))
                self.assertIn(reason, str(error.exception))
                calls = client.call_tool.await_args_list
                self.assertEqual([call.args[0] for call in calls], ["create_task", "wait_for_result"])
                self.assertEqual(calls[1].args[1]["task_id"], task_id)

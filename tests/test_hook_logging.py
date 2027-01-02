"""Regression coverage for the JSON Lines output of both sample hook handlers."""
import copy
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


class HookLoggingTests:
    handler_directory = None

    def setUp(self):
        source = REPOSITORY_ROOT / self.handler_directory / "hooks" / "scripts" / "hooks.py"
        spec = importlib.util.spec_from_file_location(
            f"logging_test_{self.handler_directory[1:]}", source
        )
        self.handler = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.handler)
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.hooks_directory = Path(temporary.name) / "hooks"
        self.log_path = self.hooks_directory / "logs" / "hooks-log.jsonl"
        location = self.hooks_directory / "scripts" / "hooks.py"
        file_patch = patch.object(self.handler, "__file__", str(location))
        file_patch.start()
        self.addCleanup(file_patch.stop)

    def write_config(self, filename, disabled):
        directory = self.hooks_directory / "config"
        directory.mkdir(parents=True, exist_ok=True)
        (directory / filename).write_text(
            json.dumps({"disableLogging": disabled}), encoding="utf-8"
        )

    def event(self, message):
        return {
            "hook_event_name": "Stop",
            "type": "Stop",
            "last_assistant_message": message,
        }

    def test_each_event_is_one_parseable_json_line(self):
        messages = ["First event", "İstanbul\nsecond line\twith a quote: \" and \\ path"]
        for message in messages:
            self.handler.log_hook_data(self.event(message))

        with self.log_path.open(encoding="utf-8") as stream:
            records = [json.loads(line) for line in stream]

        self.assertEqual(len(records), len(messages))
        self.assertEqual(
            [record["last_assistant_message"] for record in records], messages
        )
        self.assertTrue(self.log_path.read_bytes().endswith(b"\n"))

    def test_append_preserves_existing_record(self):
        self.log_path.parent.mkdir(parents=True)
        existing = '{"history": "preserved"}\n'
        self.log_path.write_text(existing, encoding="utf-8")
        self.handler.log_hook_data(self.event("New event"))

        with self.log_path.open(encoding="utf-8") as stream:
            records = [json.loads(line) for line in stream]

        self.assertEqual(len(records), 2)
        self.assertEqual(records[0], {"history": "preserved"})
        self.assertEqual(records[1]["last_assistant_message"], "New event")

    def test_local_disabled_logging_creates_no_log(self):
        self.write_config("hooks-config.json", False)
        self.write_config("hooks-config.local.json", True)
        self.handler.log_hook_data(self.event("Should not be logged"))

        self.assertFalse(self.log_path.exists())

    def test_local_config_can_enable_logging(self):
        self.write_config("hooks-config.json", True)
        self.write_config("hooks-config.local.json", False)
        self.handler.log_hook_data(self.event("Logging enabled locally"))

        self.assertTrue(self.log_path.exists())
        self.assertGreater(self.log_path.stat().st_size, 0)

    def test_logging_does_not_mutate_the_input_event(self):
        event = self.event("Unchanged input")
        event.update({"cwd": "/synthetic/project", "transcript_path": "/synthetic/log"})
        original = copy.deepcopy(event)
        self.handler.log_hook_data(event)

        self.assertEqual(event, original)


class ClaudeHookLoggingTests(HookLoggingTests, unittest.TestCase):
    handler_directory = ".claude"


class CodexHookLoggingTests(HookLoggingTests, unittest.TestCase):
    handler_directory = ".codex"


if __name__ == "__main__":
    unittest.main()

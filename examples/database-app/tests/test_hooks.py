import importlib.util
import io
import json
import os
import subprocess
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


def load_script(name):
    spec = importlib.util.spec_from_file_location(f"hook_{name}", SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


hook = load_script("bootstrap")
config = load_script("check_config")


class HookTests(unittest.TestCase):
    def test_firewall_rejects_missing_private_wildcard_ipv6_and_ranges(self):
        for value in ("", "0.0.0.0", "127.0.0.1", "10.0.0.1", "::1", "8.8.8.8/24"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                config.validate_client_ip(value)
        config.validate_client_ip("8.8.8.8")

    @patch.dict(os.environ, {
        "AZURE_SUBSCRIPTION_ID": "test-subscription",
        "SQL_SERVER": "example.database.windows.net",
        "SQL_DATABASE": "example",
        "WEB_IDENTITY_CLIENT_ID": "test-client",
    }, clear=True)
    @patch.object(hook.shutil, "which", return_value="az")
    @patch.object(hook.subprocess, "run")
    def test_hook_transfers_token_only_on_stdin_and_cleans_up(self, run, which):
        run.return_value.stdout = "test-token\n"
        with redirect_stdout(io.StringIO()) as output:
            hook.main()
        calls = run.call_args_list
        token_call = next(call for call in calls if "get-access-token" in call.args[0])
        self.assertIn("test-subscription", token_call.args[0])
        docker_call = next(call for call in calls if call.args[0][:2] == ["docker", "run"])
        self.assertEqual(json.loads(docker_call.kwargs["input"])["access_token"], "test-token")
        self.assertEqual(json.loads(docker_call.kwargs["input"])["client_id"], "test-client")
        self.assertNotIn("principal_id", json.loads(docker_call.kwargs["input"]))
        for call in calls:
            self.assertNotIn("test-token", " ".join(call.args[0]))
        self.assertNotIn("test-token", output.getvalue())
        self.assertEqual(calls[-2].args[0][:3], ["docker", "rm", "-f"])
        self.assertEqual(calls[-1].args[0][:3], ["docker", "image", "rm"])

    @patch.dict(os.environ, {
        "AZURE_SUBSCRIPTION_ID": "test-subscription",
        "SQL_SERVER": "example.database.windows.net",
        "SQL_DATABASE": "example",
        "WEB_IDENTITY_CLIENT_ID": "test-client",
    }, clear=True)
    @patch.object(hook.shutil, "which", return_value="az")
    @patch.object(hook.time, "sleep")
    @patch.object(hook.subprocess, "run")
    def test_failed_hook_retries_then_cleans_up(self, run, sleep, which):
        def result(command, **kwargs):
            if command[:2] == ["docker", "run"]:
                raise subprocess.CalledProcessError(
                    1, command,
                    stderr="sensitive-test-detail\nERROR database_app: Bootstrap failed; "
                           "SQLSTATE=42000; SQLCODES=40615\n",
                )
            return subprocess.CompletedProcess(command, 0, stdout="test-token")

        run.side_effect = result
        with redirect_stdout(io.StringIO()), self.assertRaises(RuntimeError) as error:
            hook.main()
        self.assertNotIn("sensitive-test-detail", str(error.exception))
        self.assertIn("SQLSTATE=42000; SQLCODES=40615", str(error.exception))
        self.assertEqual(sleep.call_count, 5)
        self.assertEqual(run.call_args_list[-2].args[0][:3], ["docker", "rm", "-f"])
        self.assertEqual(run.call_args_list[-1].args[0][:3], ["docker", "image", "rm"])


if __name__ == "__main__":
    unittest.main()

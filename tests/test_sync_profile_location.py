import base64
import importlib.util
import pathlib
import unittest
from unittest.mock import Mock


SCRIPT = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "sync_profile_location.py"
SPEC = importlib.util.spec_from_file_location("sync_profile_location", SCRIPT)
sync_module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(sync_module)

REPO = "LuisQin01/LuisQin01"
OWNER = "LuisQin01"


def readme(city="Shanghai", before="intro", after="\nOther content"):
    return (
        before + sync_module.START + " · 📍 " + city + sync_module.END + after
    )


def file_response(content, sha="current-sha"):
    return {
        "type": "file", "encoding": "base64", "sha": sha,
        "content": base64.b64encode(content.encode()).decode(),
    }


def user_response(location):
    return {"login": OWNER, "location": location}


class LocationSyncTests(unittest.TestCase):
    def test_special_characters_preserve_everything_outside_markers(self):
        original = readme(before="<p>NWPU · M.S. '28", after="</p>\nKEEP THIS\n")
        result = sync_module.replace_location(original, "西安 & <China> '城'")
        self.assertEqual(
            result,
            "<p>NWPU · M.S. '28" + sync_module.START
            + " · 📍 西安 &amp; &lt;China&gt; '城'" + sync_module.END
            + "</p>\nKEEP THIS\n",
        )

    def test_null_or_blank_location_removes_separator_and_pin(self):
        for value in (None, "", " \t "):
            with self.subTest(value=value):
                location = sync_module.profile_location(user_response(value), OWNER)
                self.assertEqual(
                    sync_module.replace_location(readme(), location),
                    "intro" + sync_module.START + sync_module.END + "\nOther content",
                )

    def test_invalid_user_response_is_not_treated_as_clearing_location(self):
        for profile in (
            {"login": OWNER}, {"message": "API rate limit exceeded"},
            {"login": "someone-else", "location": "Shanghai"},
            {"login": OWNER, "location": {"city": "Shanghai"}},
        ):
            with self.subTest(profile=profile):
                client = Mock()
                client.request.return_value = profile
                with self.assertRaises(sync_module.SyncError):
                    sync_module.sync(client, REPO, "main")
                self.assertEqual(client.request.call_count, 1)

    def test_unchanged_location_makes_no_put(self):
        client = Mock()
        client.request.side_effect = [user_response("Shanghai"), file_response(readme())]
        self.assertEqual(sync_module.sync(client, REPO, "main"), "unchanged")
        self.assertTrue(all(call.args[0] == "GET" for call in client.request.call_args_list))

    def test_api_error_leaves_readme_untouched(self):
        client = Mock()
        client.request.side_effect = sync_module.APIError("unavailable", 503)
        with self.assertRaises(sync_module.APIError):
            sync_module.sync(client, REPO, "main")
        self.assertEqual(client.request.call_count, 1)
        self.assertEqual(client.request.call_args.args[0], "GET")

    def test_conflict_refetches_and_preserves_concurrent_readme_edit(self):
        client = Mock()
        client.request.side_effect = [
            user_response("Xi'An, China"), file_response(readme(), "old-sha"),
            sync_module.APIError("conflict", 409),
            file_response(readme(after="\nNEW CONTENT FROM ANOTHER EDIT"), "new-sha"),
            {"commit": {"sha": "saved-sha"}},
        ]
        self.assertEqual(sync_module.sync(client, REPO, "main"), "updated")
        writes = [call for call in client.request.call_args_list if call.args[0] == "PUT"]
        self.assertEqual(len(writes), 2)
        last_payload = writes[-1].args[2]
        self.assertEqual(last_payload["sha"], "new-sha")
        self.assertEqual(last_payload["branch"], "main")
        content = base64.b64decode(last_payload["content"]).decode()
        self.assertIn("NEW CONTENT FROM ANOTHER EDIT", content)
        self.assertIn(" · 📍 Xi'An, China", content)

    def test_second_conflict_stops_without_unbounded_retry(self):
        client = Mock()
        client.request.side_effect = [
            user_response("西安"), file_response(readme()),
            sync_module.APIError("conflict", 409), file_response(readme(), "next-sha"),
            sync_module.APIError("conflict", 409),
        ]
        with self.assertRaises(sync_module.APIError):
            sync_module.sync(client, REPO, "main")
        self.assertEqual(client.request.call_count, 5)

    def test_uncertain_put_timeout_is_not_retried(self):
        client = Mock()
        client.request.side_effect = [
            user_response("西安"), file_response(readme()),
            sync_module.APIError("Update outcome is unknown"),
        ]
        with self.assertRaises(sync_module.APIError):
            sync_module.sync(client, REPO, "main")
        self.assertEqual(client.request.call_count, 3)
        opener = Mock()
        opener.open.side_effect = TimeoutError()
        api = sync_module.GitHubClient("test-token", opener)
        with self.assertRaisesRegex(sync_module.APIError, "outcome is unknown"):
            api.request("PUT", "/repos/owner/repo/contents/README.md", {})
        self.assertEqual(opener.open.call_count, 1)

    def test_dry_run_makes_no_write(self):
        client = Mock()
        client.request.side_effect = [user_response("西安"), file_response(readme())]
        self.assertEqual(sync_module.sync(client, REPO, "main", dry_run=True), "would-update")
        self.assertEqual(client.request.call_count, 2)

    def test_missing_duplicate_or_reversed_markers_abort(self):
        for content in ("plain README", readme() + readme(), sync_module.END + sync_module.START):
            with self.subTest(content=content):
                with self.assertRaises(sync_module.SyncError):
                    sync_module.replace_location(content, "西安")


if __name__ == "__main__":
    unittest.main()

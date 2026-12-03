#!/usr/bin/env python3
"""Runtime tests of production reelpress modules (stdlib unittest)."""
from __future__ import annotations

import sys
import tempfile
import threading
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(ROOT))

from reelpress.jobs import JobStore  # noqa: E402
from reelpress.models import GenerateParams  # noqa: E402


class ClaimPublishTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.store = JobStore(Path(self._tmp.name) / "jobs.db")
        self.job = self.store.create(GenerateParams(topic="test topic", platforms=["youtube"]))
        self.store.update(self.job.id, result={"video_path": str(Path(self._tmp.name) / "out.mp4")}, status="succeeded")

    def tearDown(self):
        self.store.close()
        self._tmp.cleanup()

    def test_only_one_of_two_threads_wins_the_claim(self):
        winners = []

        def attempt():
            if self.store.claim_publish(self.job.id):
                winners.append(threading.current_thread().name)

        threads = [threading.Thread(target=attempt) for _ in range(8)]
        for t in threads: t.start()
        for t in threads: t.join()
        self.assertEqual(len(winners), 1)
        self.assertEqual(self.store.get(self.job.id).status, "publishing")
        self.assertFalse(self.store.claim_publish(self.job.id))

    def test_queued_or_running_jobs_cannot_be_claimed(self):
        queued = self.store.create(GenerateParams(topic="still rendering"))
        self.assertFalse(self.store.claim_publish(queued.id))
        self.store.update(queued.id, status="running")
        self.assertFalse(self.store.claim_publish(queued.id))
        self.assertEqual(self.store.get(queued.id).status, "running")

if __name__ == "__main__":
    unittest.main()


import json, os
from reelpress.config import load_settings, save_user_settings  # noqa: E402


class SettingsSaveTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.data = Path(self._tmp.name) / "data"
        self._old = os.environ.get("REELPRESS_DATA_DIR")
        os.environ["REELPRESS_DATA_DIR"] = str(self.data)

    def tearDown(self):
        if self._old is None:
            os.environ.pop("REELPRESS_DATA_DIR", None)
        else:
            os.environ["REELPRESS_DATA_DIR"] = self._old
        self._tmp.cleanup()

    def test_save_is_atomic_and_does_not_store_the_masked_hint(self):
        settings = load_settings()
        save_user_settings({"llm_api_key": "sk-live-secret-value"}, settings)
        path = self.data / "settings.json"
        self.assertFalse((self.data / "settings.json.tmp").exists())
        data = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(data["llm"]["api_key"], "sk-live-secret-value")
        leftover = self.data / "settings.json.tmp"
        leftover.write_text("PARTIAL", encoding="utf-8")
        save_user_settings({"llm_model": "gpt-test"})
        self.assertFalse(leftover.exists())
        data = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(data["llm"]["api_key"], "sk-live-secret-value")
        self.assertEqual(data["llm"]["model"], "gpt-test")

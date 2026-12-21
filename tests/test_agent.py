import unittest

from hello_agent.agent import agent_card, run


class AgentTests(unittest.TestCase):
    def test_card_has_run_url_and_a_skill(self):
        c = agent_card("https://agent.example.com/")
        self.assertEqual(c["url"], "https://agent.example.com/run")
        self.assertTrue(c["skills"])

    def test_mock_search_is_read_only_sample_data(self):
        r = run({"skill": "search_incidents", "input": {"query": "vpn"}})
        self.assertEqual(r["mode"], "mock")
        self.assertEqual(r["incidents"][0]["number"], "INC0010001")

    def test_unknown_skill_is_refused(self):
        self.assertIn("error", run({"skill": "delete_everything"}))


if __name__ == "__main__":
    unittest.main()

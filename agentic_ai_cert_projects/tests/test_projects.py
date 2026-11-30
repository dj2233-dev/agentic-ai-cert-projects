import tempfile
import unittest
from pathlib import Path

import agent as agent_module
from agent import GTMAgent
from rag import RAGService


class RAGTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rag = RAGService()

    def test_source_retrieval(self):
        result = self.rag.ask("How many evaluation questions are required for Week 2?")
        self.assertTrue(any(s["document"].startswith("01_") for s in result["sources"][:3]))

    def test_unknown_cost_abstains(self):
        result = self.rag.ask("How much does the course cost?")
        self.assertIn("couldn't find", result["answer"].lower())

    def test_product_brief_retrieval(self):
        sources = self.rag.retrieve("StudySprint college student features")
        self.assertTrue(sources[0]["document"].startswith("04_"))


class GTMTests(unittest.TestCase):
    def test_model_mode_with_fake_api_responses(self):
        class FakeModel:
            enabled = True
            model = "fake-test-model"

            def complete(self, instructions, prompt, temperature=0.2):
                if "drafting specialist" in instructions:
                    return ('{"linkedin":"Proposed StudySprint concept for students.",'
                            '"email":"Subject: Proposed StudySprint concept",'
                            '"blog":"StudySprint is an early-stage concept.",'
                            '"ads":"Explore the proposed StudySprint idea."}')
                return '{"pass":true,"notes":"Claims remain proposed; human review required."}'

        with tempfile.TemporaryDirectory() as directory:
            original = agent_module.STATE_FILE
            agent_module.STATE_FILE = Path(directory) / "campaigns.json"
            try:
                system = GTMAgent(RAGService(model=FakeModel()))
                record = system.run("StudySprint", "college students", "plan study time", "practical")
                self.assertEqual(record["mode"], "AI model")
                self.assertEqual(len(record["drafts"]), 4)
                self.assertIn("Independent LLM review", record["log"][3]["detail"])
            finally:
                agent_module.STATE_FILE = original

    def test_human_approval_and_memory(self):
        with tempfile.TemporaryDirectory() as directory:
            original = agent_module.STATE_FILE
            agent_module.STATE_FILE = Path(directory) / "campaigns.json"
            try:
                system = GTMAgent(RAGService())
                record = system.run("StudySprint", "college students", "organize study time", "practical")
                self.assertEqual(record["status"], "awaiting_human_review")
                self.assertIn("knowledge_search", [s["tool"] for s in record["log"]])
                self.assertIn("review_agent", [s["tool"] for s in record["log"]])
                self.assertEqual(system.recent()[0]["id"], record["id"])
                with self.assertRaises(PermissionError):
                    system.export(record["id"])
                system.approve(record["id"])
                self.assertIn("GTM Content Suite", system.export(record["id"]))
            finally:
                agent_module.STATE_FILE = original

    def test_unknown_product_stops(self):
        system = GTMAgent(RAGService())
        with self.assertRaises(ValueError):
            system.run("ImaginaryCompany99999", "everyone", "grow", "clear")


if __name__ == "__main__":
    unittest.main()


import unittest
from types import SimpleNamespace
from unittest.mock import patch

from email_assistant import EmailAssistantError, process_email


class ProcessEmailTests(unittest.TestCase):
    def test_rejects_empty_email(self):
        with self.assertRaises(EmailAssistantError):
            process_email("  ", "Summarize")

    def test_rejects_unknown_task(self):
        with self.assertRaises(EmailAssistantError):
            process_email("Please call me tomorrow.", "Send it")

    def test_offline_summary_is_labeled_and_uses_email_text(self):
        result = process_email(
            "Please review the proposal. The deadline is Friday.", "Summarize"
        )

        self.assertIn("Offline preview", result)
        self.assertIn("deadline is Friday", result)

    def test_offline_reply_is_a_template_not_a_claim_of_sending(self):
        result = process_email("Can we meet next week?", "Draft a reply")

        self.assertIn("[Acknowledge the main request.]", result)
        self.assertIn("Offline demo template", result)
        self.assertNotIn("sent", result.lower())

    @patch("openai.OpenAI")
    def test_groq_mode_uses_groq_endpoint_and_chat_completions(self, openai_client):
        openai_client.return_value.chat.completions.create.return_value.choices = [
            SimpleNamespace(message=SimpleNamespace(content="Summary"))
        ]

        result = process_email(
            "The meeting is Friday.", "Summarize", groq_api_key="test-key"
        )

        self.assertEqual(result, "Summary")
        openai_client.assert_called_once_with(
            api_key="test-key",
            base_url="https://api.groq.com/openai/v1",
        )
        request = openai_client.return_value.chat.completions.create.call_args.kwargs
        self.assertEqual(request["model"], "openai/gpt-oss-20b")
        self.assertEqual(request["messages"][1]["role"], "user")


if __name__ == "__main__":
    unittest.main()
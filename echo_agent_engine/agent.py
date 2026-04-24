import uuid


class EchoAgent:
    def set_up(self):
        print("EchoAgent.set_up() called")

    def query(self, *, task_id: str = None, message_text: str) -> dict:
        text = message_text.strip()
        if text.startswith("!summarise"):
            text = "This is a mock one-sentence summary of the provided text."

        return {
            "id": task_id or str(uuid.uuid4()),
            "status": {"state": "completed"},
            "artifacts": [
                {"parts": [{"type": "text", "text": text}]}
            ],
        }

import json
import uuid
from typing import Optional

import httpx


class A2AClient:
    """Minimal A2A-compliant client."""

    def __init__(self, agent_url: str):
        self.agent_url = agent_url.rstrip("/")
        self._card = None  # cached Agent Card
        self._http = httpx.Client(timeout=30)

    @staticmethod
    def _abbrev(data, limit: int = 200) -> str:
        """Return an abbreviated one-line JSON/string representation."""
        try:
            text = json.dumps(data, separators=(",", ":"), ensure_ascii=False)
        except Exception:
            text = str(data)
        text = text.replace("\n", " ")
        return text if len(text) <= limit else text[:limit] + "..."

    def fetch_agent_card(self) -> dict:
        """Fetch and cache the Agent Card."""
        if self._card is None:
            url = f"{self.agent_url}/.well-known/agent.json"
            method = "GET"

            print(f"[A2A] Request: {method} {url}")
            print("[A2A] Request payload: None")

            resp = self._http.get(url)

            print(f"[A2A] Response: {method} {url} -> {resp.status_code}")
            print(
                f"[A2A] Response payload: "
                f"{self._abbrev(resp.json())}"
            )

            resp.raise_for_status()
            self._card = resp.json()
        return self._card

    def get_skills(self) -> list:
        """Return the skills list from the cached Agent Card."""
        card = self.fetch_agent_card()
        return card.get("skills", [])

    def _build_task(
        self,
        text: str,
        task_id: Optional[str] = None,
        session_id: Optional[str] = None,
    ) -> dict:
        """Build a conformant A2A task payload."""
        return {
            "id": task_id or str(uuid.uuid4()),
            "sessionId": session_id,
            "message": {
                "role": "user",
                "parts": [{"type": "text", "text": text}],
            },
        }

    def send_task(self, text: str, **kwargs) -> dict:
        """Send a task and return the parsed response."""
        self.fetch_agent_card()
        payload = self._build_task(text, **kwargs)
        url = f"{self.agent_url}/tasks/send"
        method = "POST"

        print(f"[A2A] Request: {method} {url}")
        print(f"[A2A] Request payload: {self._abbrev(payload)}")

        resp = self._http.post(url, json=payload)

        print(f"[A2A] Response: {method} {url} -> {resp.status_code}")
        print(
            f"[A2A] Response payload: "
            f"{self._abbrev(resp.json())}"
        )

        resp.raise_for_status()

        data = resp.json()
        state = data.get("status", {}).get("state")
        if state != "completed":
            raise RuntimeError(
                "Task did not complete successfully. "
                f"status.state={state!r}"
            )

        return data

    @staticmethod
    def extract_text(response: dict) -> str:
        """
        Pull the first text part from artifacts,
        or return a file URL for file parts.
        """
        artifacts = response.get("artifacts", [])
        for artifact in artifacts:
            for part in artifact.get("parts", []):
                if part.get("type") == "text":
                    return part.get("text", "")
                if part.get("type") == "file":
                    return part.get("url", "")
        return ""

    def close(self) -> None:
        """Close the underlying HTTP client."""
        self._http.close()

    def __enter__(self):
        """Enter context manager."""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Exit context manager and close the HTTP client."""
        self.close()
        return False

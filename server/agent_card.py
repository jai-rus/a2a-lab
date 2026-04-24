AGENT_CARD = {
    "id": "echo-agent-v1",
    "name": "Echo Agent",
    "version": "1.0.0",
    "description": "A simple agent that echoes back any text it receives.",
    "url": (
        "https://echo-a2a-agent-razaamjvnq-uc.a.run.app"
    ),  # updated at deploy time
    "contact": {
        "email": "support@example.com"
    },
    "capabilities": {
        "streaming": False,
        "pushNotifications": False
    },
    "defaultInputModes": ["text/plain"],
    "defaultOutputModes": ["text/plain"],
    "skills": [
        {
            "id": "echo",
            "name": "Echo",
            "description": "Returns the user message verbatim.",
            "inputModes": ["text/plain"],
            "outputModes": ["text/plain"]
        },
        {
            "id": "summarise",
            "name": "Summarise",
            "description": "Returns a summary of the user message.",
            "inputModes": ["text/plain"],
            "outputModes": ["text/plain"]
        }
    ]
}


def validate_card(card: dict) -> bool:
    """
    Validate that an agent card contains all required fields.

    The contact field must include an email key.

    Returns:
        bool: True if all required fields are present, otherwise False.
    """
    required_fields = [
        "id",
        "name",
        "version",
        "description",
        "url",
        "contact",
        "capabilities",
        "defaultInputModes",
        "defaultOutputModes",
        "skills",
    ]

    for field in required_fields:
        if field not in card:
            return False

    if not isinstance(card["contact"], dict):
        return False

    if "email" not in card["contact"]:
        return False

    return True

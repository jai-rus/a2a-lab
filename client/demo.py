from client import A2AClient


def main():
    client = A2AClient(
        "https://echo-a2a-agent-168457256192.us-central1.run.app"
        )
    try:
        card = client.fetch_agent_card()
        print(f"Agent name: {card['name']}")

        skills = client.get_skills()
        print("Skills:")
        for skill in skills:
            print(f"- {skill['name']} ({skill['id']})")

        response = client.send_task("Hello from the client!")
        echoed_text = client.extract_text(response)
        print(f"Response: {echoed_text}")
    finally:
        client.close()


if __name__ == "__main__":
    main()

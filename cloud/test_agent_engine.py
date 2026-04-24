from vertexai.preview import reasoning_engines

agent = reasoning_engines.ReasoningEngine(
    (
        "projects/a2a-lab-493800/locations/us-central1/"
        "reasoningEngines/5602293768251244544"
    )
)

response = agent.query(message_text="Hello from Agent Engine!")
print(response)

import os
import sys
import cloudpickle
import vertexai
from vertexai.preview import reasoning_engines
import echo_agent_engine.agent as echo_agent_module
from echo_agent_engine.agent import EchoAgent

PROJECT_ID = "a2a-lab-493800"
REGION = "us-central1"
STAGING_BUCKET = f"gs://{PROJECT_ID}-a2a-staging"

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT_DIR)

cloudpickle.register_pickle_by_value(echo_agent_module)

vertexai.init(
    project=PROJECT_ID,
    location=REGION,
    staging_bucket=STAGING_BUCKET,
)

remote_agent = reasoning_engines.ReasoningEngine.create(
    EchoAgent(),
    requirements=[
        "google-cloud-aiplatform[agent_engines]==1.148.1",
        "cloudpickle==3.1.2",
        "pydantic==2.13.2",
    ],
    extra_packages=[
        os.path.join(ROOT_DIR, "echo_agent_engine"),
    ],
    display_name="Echo A2A Agent",
    description="A2A Lab - Echo Agent on Agent Engine",
    gcs_dir_name="a2a-lab-staging",
)

print("Deployed! Resource name:", remote_agent.resource_name)
print("Engine ID:", remote_agent.resource_name.split("/")[-1])

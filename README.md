# A2A Lab

This project implements a minimal Agent-to-Agent (A2A) system in Python. It includes:

- an A2A Server built with FastAPI
- an A2A Client built with `httpx`
- deployment to Google Cloud Run
- deployment to Vertex AI Agent Engine
- a short written report for the assignment sections

Cloud Run Service URL: https://echo-a2a-agent-razaamjvnq-uc.a.run.app

## Note on Project Structure

This repository differs somewhat from the assignment’s sample structure because the code was reorganized while troubleshooting deployment and import issues. The main A2A server and client logic are still close to the original design, but the Agent Engine portion changed more to accommodate packaging and runtime requirements.

## Project Structure

```text
a2a-lab/
  client/
    client.py
    demo.py
  cloud/
    deploy_agent_engine.py
    deploy_cloud_run.sh
    echo_agent_engine.py
    test_agent_engine.py
  echo_agent_engine/
    agent.py
  server/
    __init__.py
    agent_card.py
    agent_engine_wrapper.py
    Dockerfile
    handlers.py
    main.py
    requirements.txt
  image.png
  README.md
  report.md
```

## Prerequisites

Install the following before starting:

- Python 3.10 or newer
- `pip`
- Docker Desktop
- Google Cloud CLI (`gcloud`)
- a Google Cloud project with billing enabled

Enable these Google Cloud APIs:

- Cloud Run
- Artifact Registry
- Vertex AI

## Environment Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install fastapi uvicorn httpx pydantic google-cloud-aiplatform
pip install google-auth requests flake8
```

## Part 1 - Run the A2A Server Locally

Start the FastAPI server from the project root:

```bash
uvicorn server.main:app --reload --port 8000
```

Test the Agent Card endpoint:

```bash
curl http://localhost:8000/.well-known/agent.json
```

Test the task endpoint:

```bash
curl -X POST http://localhost:8000/tasks/send \
  -H "Content-Type: application/json" \
  -d '{"id":"t1","message":{"role":"user","parts":[{"type":"text","text":"Hello A2A"}]}}'
```

Test the health endpoint:

```bash
curl http://localhost:8000/health
```

## Part 2 - Run the A2A Client Locally

Make sure the local server is running first.

Run the demo client:

```bash
python client/demo.py
```

The demo should:

- fetch the agent card
- print the agent name
- print the available skills
- send a task
- print the echoed response

## Part 3 - Request/Response Structure

The client builds A2A task requests and sends them to:

```text
POST /tasks/send
```

The server advertises itself through:

```text
GET /.well-known/agent.json
```

The written answers for this part are in `report.md`.

## Part 4 - Deploy to Cloud Run

### 1. Update deployment values

Open `cloud/deploy_cloud_run.sh` and replace the placeholder project ID with your real Google Cloud project ID.

### 2. Run the deployment script

```bash
bash cloud/deploy_cloud_run.sh
```

At the end, the script prints the Cloud Run service URL.

### 3. Update the Agent Card URL

Open `server/agent_card.py` and replace the `url` field with your deployed Cloud Run URL.

Then redeploy:

```bash
bash cloud/deploy_cloud_run.sh
```

### 4. Verify the deployed Agent Card

Replace `<SERVICE_URL>` with your real Cloud Run URL:

```bash
curl https://<SERVICE_URL>/.well-known/agent.json
```

### 5. Run the client against Cloud Run

Update `client/demo.py` so the client points at your Cloud Run base URL, then run:

```bash
python client/demo.py
```

## Cloud Run Service URL

Replace this section with your actual deployed URL:

```text
https://YOUR-CLOUD-RUN-SERVICE-URL
```

## Part 5 - Deploy to Vertex AI Agent Engine

### 1. Create the staging bucket

Replace `<your-project-id>` with your real project ID:

```bash
gsutil mb -l us-central1 gs://<your-project-id>-a2a-staging
```

### 2. Update deployment values

Open `cloud/deploy_agent_engine.py` and set:

- `PROJECT_ID`
- `REGION`
- `STAGING`

### 3. Deploy the agent

```bash
python cloud/deploy_agent_engine.py
```

Record the printed Engine ID.

### 4. Test the deployed agent

Run:

```bash
python cloud/test_agent_engine.py
```

This file should query the deployed reasoning engine and print the response.

## Part 6 - Connection Trace

To generate the request/response logs required for the report, run:

```bash
python client/demo.py
```

The print statements in `client/client.py` log:

- HTTP method
- URL
- abbreviated request payload
- abbreviated response payload

Copy that terminal output into Section 6 of `report.md`.

## Linting

Run flake8 on your own project files:

```bash
flake8 client server cloud echo_agent_engine --exclude=.venv
```

If this prints nothing, the files pass flake8.

## Cleanup

To avoid charges, delete the Cloud Run service when finished:

```bash
gcloud run services delete echo-a2a-agent --region=us-central1
```

You may also remove any unused Artifact Registry images and staging resources if needed.

## Notes

- Run commands from the project root unless noted otherwise.
- If imports fail in the client, try:

```bash
python -m client.demo
```

- The Cloud Run URL in the client should be the base URL only, not the full path to `/.well-known/agent.json`.

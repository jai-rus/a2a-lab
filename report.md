Section 3
1. Why does the request use a client-generated id rather than a server-generated one? What problem does this solve in distributed systems?
A request uses a client-generated id isntead of a server-generated one because a client-generated id lets the client name the task before sending. This helps both the client and the server refer tot he same operation even if the network is unreliable. This is good for distributed systems because it helps deal with duplications and safe retries. An example of this could be if a client sends a POST and the network drops it before the response arrives. The client can retry with the same task id instead of creating a second task. The server can also then detect that the request is a retry of an existing task instead of a brand-new task. This prevents dupliate work and duplicate side effects.

2. The status.state can be 'working'. Under what circumstances would a server return this state in a non-streaming call, and how should a client react?
A server would return working when the task has been accepted but has not finished yet by the time the non-streaming HTTP request is sent. This can occur in situations where the work takes a long time such as document analysis or waiting on tools. In these cases, the client should not treat the response as a final output. Instead, it should treat it like as an inprogress state, while also preserving the task id and and retry again in a few minutes. The client should avoid calling the task successful until it receives completed.

3. What is the purpose of the sessionId field? Give a concrete example of two related tasks that should share a session.
A sessionId groups multiple task requests into the same ongoing conversation or workflow. Its main purpose is to preserve continuity, context, and correlation across related tasks. An example of this would be Task 1 where you ask the agent to summarize a report and Task 2 where you ask the agent to extract the main ideas from that summary. These two tasks should share the same session Id because the second task depends on the context from the first task.

4. The parts array supports types text, file, and data. Describe a realistic multi-agent workflow where all three part types appear in a single conversation.
A realistic example is a report workflow involving several agents. A user sends a text part saying: "Anaylsze this sales report and provide a summary". The same request includes a file part pointing to a pdf containing the full report. It also includes a data part with structured metadata that include things such as region or currency. From there, a document-reading agent parses the file, an analytics agent uses the structured data to filter the numbers, and a summarization agent produces the final response. In this one conversation, text carries the human instruction, file carries the source, and data carried the context that other agents can use.

Section 4
5a. What the --allow-unauthenticated flag does and its security implications 
The --allow-unauthenticated flag makes the Cloud Run service publicly accessible without requiring Google Cloud authentication. This allows anyone with the service URL to send requests to the API which is good for testing, but it means the endpoint is exposed to the internet. This could cause it to receive unwanted traffic or abuse unless additional protections are used.

5b. How Cloud Run scales to zero and what cold start latency means for A2A clients.
Cloud Run can automatically scale the service down to zero running instances when there is no traffic. This reduces cost because you only pay while requests are being served. When a new request arrives after the service scaled down to zero, Cloud Run must start a new container instance first. This startup delay is called a cold start latency. This means that for A2A clients, the first request after a period of inactivity may take longer than usual, while later requests will take the normal amount of time usually.

Section 5
6a. Explain the difference between deploying to Cloud Run vs Agent Engine in terms of operational burden and use-case fit
Deploying to Cloud Run is a more general deployment target. The packaged app is usually a container or function, exposes HTTP endpoints, and is run on Google's serverless infrastructure. Because of this, Google will handle all the underlying servers and scaling, but we still own more of the application tasks such as container building or deploying, request traffic, and the API shape. Deploying to Cloud Run is better when the app isn't just a agent or when you need maximum flexibility over runtime behavior, libraries, networking, and any surrounding service architecture. Vertex AI Agent Engine has a more narrow use case, but because of that is more specialized in its tasks. It is specifically designed around agent frameworks and agent lifecycles. It supports agent frameworks, agent deployment objects, managed runtime operations, and more. This results in less operational burden for ageint specific infrastructure since the platofrm is already shaped around deploying an agent.

6b. Explain why the wrapper class uses a synchronous query() method even though the underlying handler is async.
The wrapper uses synchronous query() becuase it is gives the caller a standard way to ask the agent for a final answer. Even though the real work will happen asynchrnously, the caller doesn't need to deal with that complexity and is therefore abstracted from them.

Section 6:
Log Output: [A2A] Request: GET https://echo-a2a-agent-168457256192.us-central1.run.app/.well-known/agent.json
[A2A] Request payload: None
[A2A] Response: GET https://echo-a2a-agent-168457256192.us-central1.run.app/.well-known/agent.json -> 200
[A2A] Response payload: {"id":"echo-agent-v1","name":"Echo Agent","version":"1.0.0","description":"A simple agent that echoes back any text it receives.","url":"https://echo-a2a-agent-razaamjvnq-uc.a.run.app","contact":{"ema...
Agent name: Echo Agent
Skills:
- Echo (echo)
- Summarise (summarise)
[A2A] Request: POST https://echo-a2a-agent-168457256192.us-central1.run.app/tasks/send
[A2A] Request payload: {"id":"4f5ff763-e9fc-4bb4-b134-af35f87161f9","sessionId":null,"message":{"role":"user","parts":[{"type":"text","text":"Hello from the client!"}]}}
[A2A] Response: POST https://echo-a2a-agent-168457256192.us-central1.run.app/tasks/send -> 200
[A2A] Response payload: {"id":"4f5ff763-e9fc-4bb4-b134-af35f87161f9","status":{"state":"completed"},"artifacts":[{"parts":[{"type":"text","text":"Hello from the client!"}]}]}
Response: Hello from the client!

UML Sequence Diagram 
![alt text](image.png)

If a client loses the network connection after sending the POST but before receiving the response, how could it safely retry? 
A client could safely retry by resending the same task request with the same client generated id. By doing this instead of creating a new one, it allows the server to recognize the retry as the same task and avoid doing the work again.

What field in the A2A protocol helps with idempotency?
The id field in the task request helps with idempotency.
# Agent Workbench user starter

A small, working agent you can run with no account, then change into your own. It is the starting point for the
"Deploy your own agent" path in the Agentic AI Nerds Workbench.

## What you get
- `hello_agent/agent.py`: one read-only skill, a JSON `/run` endpoint and the A2A agent card at `/.well-known/agent-card.json`.
- `hello_agent/connector.py`: a mock connector (sample data). Replace it with a read-only call to your own system.
- `tests/`: unit tests that run offline. `Dockerfile`, `.github/workflows/test.yml`, `.env.example`, `AGENT_MANIFEST.yaml`.

## Run it
```
python -m unittest discover -s tests -v     # tests
python -m hello_agent.agent                  # serves on :8080 in mock mode
curl localhost:8080/.well-known/agent-card.json
```

## Make it yours
1. Compose an agent in the Workbench (My Workbench, My agents) and choose **Export manifest**. Put it in `AGENT_MANIFEST.yaml`.
2. Edit `connector.py` to read your own system, read-only. Keep secrets in environment variables, never in the repository.
3. Deploy the container in **your own** cloud account, with your own model key if you add a model.
4. In the Workbench, My agents, **Register** the public https endpoint. The Workbench checks the agent card and the health, and keeps the agent private to you.
5. To share it, choose **Request sharing**. It stays private until an administrator reviews and approves it.

## Rules
- The Workbench never receives your code, your secrets or your cloud credentials; it stores only metadata (endpoint, version, protocol, repository link).
- Skills are read-only. Do not add write actions without your own review.
- The endpoint must be public https on the standard port and serve the agent card on its own host.

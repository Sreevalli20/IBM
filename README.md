
# AIPIOMS - AI-Based Predictive Infrastructure Optimization & Monitoring System (Proof-of-Concept)

This repository is a **proof-of-concept** for the IBM watsonx Orchestrate hackathon submission (Industry, Innovation & Infrastructure).
It simulates an agentic AI system with three agents (Monitoring, Predictive Maintenance, Optimization) and a simple Flask dashboard.
**Important:** This POC *simulates* agent logic and orchestration locally. To integrate with IBM watsonx Orchestrate and watsonx.ai, follow the instructions in the "IBM Integration" section below.

## What’s included
- `app.py` — Minimal Flask web dashboard showing simulated sensor streams and agent alerts.
- `simulate_data.py` — Simple simulator that streams random sensor readings to the app (via in-memory file).
- `agents/` — Simulated agent scripts:
  - `monitoring_agent.py` — reads sensor data and flags anomalies.
  - `predictive_agent.py` — uses basic heuristics to "predict" failures (placeholder for watsonx models).
  - `optimization_agent.py` — recommends energy-saving actions.
  - `orchestrate_simulator.py` — simulates orchestration (triggering notifications/workflows).
- `templates/index.html` & `static/main.js` — Frontend dashboard.
- `sample_config.json` — Example config file for thresholds and agent behavior.

## Quick start (local demo)
1. (Optional) Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate   # on Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. Run the simulator in one terminal (it writes simulated data to a local JSON file every second):
   ```bash
   python simulate_data.py
   ```
3. In another terminal, run monitoring + orchestrator in background (or run them manually):
   ```bash
   python agents/monitoring_agent.py
   python agents/predictive_agent.py
   python agents/optimization_agent.py
   ```
   These scripts will print alerts and write to `data/alerts.json` that the dashboard reads.
4. Run the Flask app:
   ```bash
   python app.py
   ```
5. Open `http://127.0.0.1:5000` in your browser to view the dashboard. The dashboard refreshes every 2 seconds.

## How this maps to the hackathon deliverables
- **Video demo**: Screen-record the dashboard, show an anomaly, let Predictive Agent create a maintenance ticket (printed alert), and show Orchestrate Simulator triggering a notification. Narrate where IBM watsonx Orchestrate would replace the `orchestrate_simulator.py` to run real workflows.
- **Problem & solution**: Use your previously prepared 500-word statement and the agent usage statement when submitting.
- **Agentic AI usage**: Replace the placeholder agent logic with calls to watsonx.ai models and use watsonx Orchestrate API/SDK to register agents and workflows.

## IBM Integration (how to replace simulation with watsonx)
1. Create an IBM Cloud / watsonx account and provision **watsonx Orchestrate** and **watsonx.ai** services.
2. Replace agent logic:
   - In `agents/predictive_agent.py`, call watsonx.ai time-series / forecasting endpoints to infer failure probabilities.
   - Monitoring agent can use watsonx models for anomaly detection if desired.
3. Replace `orchestrate_simulator.py`:
   - Use the watsonx Orchestrate SDK/API to create and trigger orchestrations (workflows) that send Slack messages, create tickets, or call other enterprise systems.
4. Add secure storage for API keys and credentials (do NOT hard-code). Follow IBM best practices.
5. Update `README.md` and `sample_config.json` with any environment variables needed.

## Notes & Limitations
- This POC is intentionally self-contained and offline-friendly to allow quick demonstration without external services.
- For real submissions, ensure you follow IBM's terms of service and **do not include any sensitive client data**.
- The code is for demonstration only and omits production concerns (auth, scaling, persistence).

---
Good luck with the hackathon! If you want, I can:
- Add sample watsonx API call templates (commented) in the agent scripts.
- Produce a short script that records the demo steps for your 3-minute video.
- Convert this to a Docker-compose setup for easier deployment.

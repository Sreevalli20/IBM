
# orchestrate_simulator.py
# This script demonstrates how Orchestrate would be called to create workflows.
# In production, replace this with watsonx Orchestrate SDK/API calls.
import time, json, os
DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')
ALERTS_FILE = os.path.join(DATA_DIR, 'alerts.json')

def watch_and_trigger():
    last_len = 0
    while True:
        alerts = {"alerts":[]}
        try:
            with open(ALERTS_FILE,'r') as f:
                alerts = json.load(f)
        except:
            alerts = {"alerts":[]}
        if len(alerts.get('alerts',[]))>last_len:
            newest = alerts['alerts'][0]
            # Simulate an orchestrate action: create ticket / send notification
            print('ORCHESTRATE -> Triggering workflow for alert:', newest.get('msg'))
            # In real integration: call watsonx Orchestrate SDK here
            last_len = len(alerts.get('alerts',[]))
        time.sleep(2)

if __name__=='__main__':
    watch_and_trigger()

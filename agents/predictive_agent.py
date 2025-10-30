
# predictive_agent.py
# Simple heuristic-based 'prediction' - if vibration trend increases for consecutive readings, flag potential failure.
import time, json, os, collections
DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')
SENSOR_FILE = os.path.join(DATA_DIR, 'sensors.json')
ALERTS_FILE = os.path.join(DATA_DIR, 'alerts.json')

history = collections.defaultdict(list)
WINDOW = 6  # last 6 seconds

def read_sensors():
    try:
        with open(SENSOR_FILE,'r') as f:
            return json.load(f).get('sensors',[])
    except:
        return []

def push_alert(alert):
    alerts = {"alerts":[]}
    if os.path.exists(ALERTS_FILE):
        try:
            with open(ALERTS_FILE,'r') as f:
                alerts = json.load(f)
        except:
            alerts = {"alerts":[]}
    alerts['alerts'].insert(0, alert)
    alerts['alerts'] = alerts['alerts'][:20]
    with open(ALERTS_FILE,'w') as f:
        json.dump(alerts,f)

print('Predictive agent started (heuristic).')
while True:
    sensors = read_sensors()
    ts = int(time.time())
    for s in sensors:
        if s.get('type')=='vibration':
            history[s['id']].append(s['value'])
            if len(history[s['id']])>WINDOW:
                history[s['id']].pop(0)
            if len(history[s['id']])==WINDOW:
                # simple trend: increasing average and above a nominal value
                if sum(history[s['id']][-3:]) > sum(history[s['id']][:3]) and sum(history[s['id']]) / WINDOW > 4.0:
                    push_alert({"level":"PREDICTIVE", "msg":f"Potential failure predicted for {s['id']} (vibration trend).", "ts": ts})
                    print('PREDICTION ->', s['id'])
    time.sleep(2)

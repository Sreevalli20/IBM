
# monitoring_agent.py
# Watches sensors.json and produces simple alerts into alerts.json
import time, json, os
DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')
DATA_DIR = os.path.normpath(DATA_DIR)
SENSOR_FILE = os.path.join(DATA_DIR, 'sensors.json')
ALERTS_FILE = os.path.join(DATA_DIR, 'alerts.json')

THRESHOLDS = {
    "vibration": 8.0,
    "temperature": 60.0,
    "energy": 200.0
}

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

print('Monitoring agent started. Thresholds:', THRESHOLDS)
while True:
    sensors = read_sensors()
    ts = int(time.time())
    for s in sensors:
        ttype = s.get('type')
        val = s.get('value',0)
        if ttype in THRESHOLDS and val > THRESHOLDS[ttype]:
            push_alert({"level":"CRITICAL", "msg":f"{s.get('id')} {ttype}={val} exceeds {THRESHOLDS[ttype]}", "ts": ts})
            print('ALERT ->', s.get('id'), val)
    time.sleep(1)

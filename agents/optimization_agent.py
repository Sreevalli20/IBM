
# optimization_agent.py
# Recommends simple energy-saving actions when energy usage high.
import time, json, os
DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')
SENSOR_FILE = os.path.join(DATA_DIR, 'sensors.json')
ALERTS_FILE = os.path.join(DATA_DIR, 'alerts.json')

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

print('Optimization agent started.')
while True:
    sensors = read_sensors()
    ts = int(time.time())
    for s in sensors:
        if s.get('type')=='energy' and s.get('value',0) > 150:
            push_alert({"level":"RECOMMENDATION", "msg":"Energy high: consider load balancing or dimming non-critical loads.", "ts": ts})
            print('RECOMMEND -> energy high')
    time.sleep(5)

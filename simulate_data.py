
import time, json, os, random
DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

SENSOR_FILE = os.path.join(DATA_DIR, 'sensors.json')

sensors = [
    {"id":"motor_1","type":"vibration","value":0.0},
    {"id":"motor_2","type":"vibration","value":0.0},
    {"id":"temp_1","type":"temperature","value":0.0},
    {"id":"power_1","type":"energy","value":0.0},
]

def write():
    payload = {"sensors":[{"id":s["id"],"type":s["type"],"value":round(s["value"],2),"ts":int(time.time())} for s in sensors]}
    with open(SENSOR_FILE,'w') as f:
        json.dump(payload,f)

print('Starting sensor simulator. Writing to', SENSOR_FILE)
while True:
    # random walk
    sensors[0]['value'] = max(0, sensors[0]['value'] + random.uniform(-0.5, 1.2))
    sensors[1]['value'] = max(0, sensors[1]['value'] + random.uniform(-0.3, 0.8))
    sensors[2]['value'] = 20 + random.uniform(-1.5, 3.5)  # temperature
    sensors[3]['value'] = 100 + random.uniform(-10, 20)  # energy usage
    write()
    time.sleep(1)

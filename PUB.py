import random
import time

from matplotlib import rc
import paho.mqtt.client as mqtt
BROKER_HOST="localhost"
BROKER_PORT=1883
QOS=1
INTERVAL=2

def on_connect(client, userdata, flags, rc,properties=None):
    if rc==0:
        print(f"Connected to MQTT Broker! {BROKER_HOST}:{BROKER_PORT}")
    else:
        print(f"Echec connection: {rc}")
    

def on_disconnect(client, userdata, flags, rc,properties=None):
    print(f"Disconnected (code {rc})")

client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
    client_id="simulateur-capteurs"

) 
client.on_connect = on_connect
client.on_disconnect = on_disconnect
try:
    client.connect(BROKER_HOST, BROKER_PORT, keepalive=60)
except ConnectionRefusedError:
    raise SystemExit(f"Impossible de se connecter au broker MQTT {BROKER_HOST}:{BROKER_PORT}")

client.loop_start()
try:
    while True:
        for i in (1,2):
            payload = round(20+i*random.uniform(-1, 1), 1)
            topic = f"capteur/{i}/telemetrie"
            info = client.publish(topic, payload=payload, qos=QOS)
            print(f"{topic} => {payload} ")
        time.sleep(INTERVAL)
except KeyboardInterrupt:
    print("Arrêt du simulateur de capteurs")
finally:
    client.loop_stop()
    client.disconnect()
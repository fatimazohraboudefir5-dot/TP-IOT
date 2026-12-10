import paho.mqtt.client as mqtt
def on_connect(client, userdata, flags, rc, properties=None):
    print(f"Connected with result code {rc}")
    client.subscribe("capteur/+/telemetrie")
def on_message(client, userdata, msg):
    print("Received message:" , msg.payload.decode())
client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message
client.connect("localhost", 1883, 68)
client.loop_forever()

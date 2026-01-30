import paho.mqtt.client as mqtt
from cryptography.fernet import Fernet
BROKER = "test.mosquitto.org"
PORT = 1883
TOPIC = "fau/iot/assignment1/secure/jacob" # Must match publisher topic
# Load same encryption key
with open("secret.key", "rb") as f:
	key = f.read()
cipher = Fernet(key)
def on_connect(client, userdata, flags, rc):
	print("Connected with result code:", rc)
	client.subscribe(TOPIC)
	print("Subscribed to:", TOPIC)
def on_message(client, userdata, msg):
	encrypted_payload = msg.payload
	decrypted_message = cipher.decrypt(encrypted_payload).decode("utf-8")
	print("Received Decrypted:", decrypted_message)
client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message
client.connect(BROKER, PORT, 60)
client.loop_forever()

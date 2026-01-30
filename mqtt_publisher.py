import time
import paho.mqtt.client as mqtt
from cryptography.fernet import Fernet
BROKER = "test.mosquitto.org"
PORT = 1883
TOPIC = "fau/iot/assignment1/secure/jacob"
# Load encryption key
with open("secret.key", "rb") as f:
	key = f.read()
cipher = Fernet(key)
# REQUIRED: Message must contain your name
student_name = "jacob"
plain_message = f"Student: {student_name} | Time: {time.strftime('%H:%M:%S')}"
# Encrypt message
encrypted_message = cipher.encrypt(plain_message.encode("utf-8"))
# Publish encrypted message
client = mqtt.Client()
client.connect(BROKER, PORT, 60)
client.publish(TOPIC, encrypted_message)
print("Published Encrypted:", encrypted_message)
client.disconnect()

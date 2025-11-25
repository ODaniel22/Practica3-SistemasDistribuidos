import paho.mqtt.client as mqtt
import json
import time
import random
import os
from datetime import datetime

# Configuración
BROKER_HOST = "mosquitto"
BROKER_PORT = 1883
SLAVE_ID = os.environ.get('SLAVE_ID')
TOPIC_REGISTER = "register"
TOPIC_WORK = "work"
TOPIC_RESULTS = "results"

def get_current_timestamp():
    return datetime.now().strftime("%a %b %d %H:%M:%S %z %Y")

def on_connect(client, userdata, flags, rc):
    print(f"Slave {SLAVE_ID} conectado al broker MQTT con código: {rc}")
    
    # Suscribirse al tópico work
    client.subscribe(TOPIC_WORK)
    print(f"Slave {SLAVE_ID} suscrito al tópico '{TOPIC_WORK}'")
    
    # Registrarse inmediatamente después de conectar
    register_msg = {
        "slave_id": SLAVE_ID,
        "ip": "localhost",  # En Docker, esto se resuelve internamente
        "timestamp": get_current_timestamp()
    }
    
    client.publish(TOPIC_REGISTER, json.dumps(register_msg))
    print(f"Slave {SLAVE_ID} envió registro: {register_msg}")

def on_message(client, userdata, msg):
    if msg.topic == TOPIC_WORK:
        payload = msg.payload.decode('utf-8')
        print(f"\nSlave {SLAVE_ID} recibió mensaje WORK: {payload}")
        
        try:
            data = json.loads(payload)
            if data.get('slave_id') == SLAVE_ID:
                print(f"Tarea asignada a {SLAVE_ID}")
                
                # Simular trabajo
                duration = random.randint(1, 10)
                print(f"Slave {SLAVE_ID} procesando por {duration} segundos...")
                time.sleep(duration)
                
                # Enviar resultado
                result_msg = {
                    "slave_id": SLAVE_ID,
                    "duration": duration,
                    "timestamp": get_current_timestamp()
                }
                
                client.publish(TOPIC_RESULTS, json.dumps(result_msg))
                print(f"Slave {SLAVE_ID} envió resultado: {result_msg}")
            else:
                print(f"Tarea no destinada a {SLAVE_ID}, ignorando...")
                
        except json.JSONDecodeError:
            print(f"Error decodificando JSON: {payload}")

# Configurar cliente MQTT
client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

print(f"Conectando Slave {SLAVE_ID} al broker MQTT...")
client.connect(BROKER_HOST, BROKER_PORT, 60)
print(f"Slave {SLAVE_ID} conectado y listo...")

client.loop_forever()

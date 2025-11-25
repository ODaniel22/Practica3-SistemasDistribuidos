import paho.mqtt.client as mqtt
import json
import time

# Configuración
BROKER_HOST = "mosquitto"
BROKER_PORT = 1883
TOPIC_REGISTER = "register"
TOPIC_START = "start"
TOPIC_WORK = "work"
TOPIC_RESULTS = "results"

slaves = []

def on_connect(client, userdata, flags, rc):
    print(f"Master conectado al broker MQTT con código: {rc}")
    client.subscribe(TOPIC_REGISTER)
    client.subscribe(TOPIC_RESULTS)
    client.subscribe(TOPIC_START)

def on_message(client, userdata, msg):
    global slaves
    topic = msg.topic
    payload = msg.payload.decode('utf-8')
    
    print(f"\n--- Mensaje recibido en tópico '{topic}' ---")
    print(f"Contenido: {payload}")
    
    if topic == TOPIC_REGISTER:
        # Registrar slave
        data = json.loads(payload)
        slaves.append(data)
        print(f"Slave registrado: {data['slave_id']}")
        print(f"Slaves registrados: {[s['slave_id'] for s in slaves]}")
        
    elif topic == TOPIC_START:
        # Iniciar distribución de tareas
        print("Iniciando distribución de tareas...")
        for slave in slaves:
            work_msg = {
                "slave_id": slave['slave_id']
            }
            client.publish(TOPIC_WORK, json.dumps(work_msg))
            print(f"Tarea enviada a slave: {slave['slave_id']}")
            
    elif topic == TOPIC_RESULTS:
        # Recibir resultados
        data = json.loads(payload)
        print(f"Resultado recibido de {data['slave_id']}:")
        print(f"   ⏱️Duración: {data['duration']} segundos")
        print(f"     Timestamp: {data['timestamp']}")

# Configurar cliente MQTT
client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

print("Conectando Master al broker MQTT...")
client.connect(BROKER_HOST, BROKER_PORT, 60)
print("Master conectado y escuchando...")

client.loop_forever()

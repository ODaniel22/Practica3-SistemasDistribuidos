#!/bin/bash

echo "Iniciando Sistema Distribuido Master/Slave..."

docker network create ds-net 2>/dev/null || echo "Red ds-net ya existe"

echo "Iniciando broker MQTT..."
docker run -d --name mosquitto --network ds-net -p 1883:1883 -v $(pwd)/mosquitto.conf:/mosquitto/config/mosquitto.conf eclipse-mosquitto

echo "Esperando que el broker MQTT este listo..."
sleep 5

echo "Iniciando Master..."
docker build -t master-image master/
docker run -d --name master --network ds-net master-image

echo "Iniciando Slaves..."
docker build -t slave-image slave/

for i in {1..5}; do
    echo "Iniciando Slave worker$i..."
    docker run -d --name "slave$i" --network ds-net -e "SLAVE_ID=worker$i" slave-image
done

echo "Sistema iniciado correctamente!"
docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"

echo ""
echo "Para iniciar las tareas, ejecute:"
echo "   mosquitto_pub -h localhost -t start -m '{}'"
echo ""
echo "Para ver logs del Master:"
echo "   docker logs master -f"
echo ""
echo "Para ver logs de un Slave:"
echo "   docker logs slave1 -f"

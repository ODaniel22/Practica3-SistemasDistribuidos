#!/bin/bash

echo "Deteniendo Sistema Distribuido Master/Slave..."

echo "Eliminando contenedores..."
docker stop master 2>/dev/null && docker rm master 2>/dev/null
docker stop mosquitto 2>/dev/null && docker rm mosquitto 2>/dev/null

for i in {1..5}; do
    docker stop "slave$i" 2>/dev/null && docker rm "slave$i" 2>/dev/null
done

echo "Eliminando imagenes..."
docker rmi master-image 2>/dev/null
docker rmi slave-image 2>/dev/null

echo "Eliminando red..."
docker network rm ds-net 2>/dev/null

echo "Sistema detenido correctamente!"

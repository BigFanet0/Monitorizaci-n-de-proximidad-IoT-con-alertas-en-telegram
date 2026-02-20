# Sistema de Monitorización de Proximidad IoT con Alertas en Telegram

Este proyecto consiste en un sistema de monitoreo en tiempo real que mide la distancia mediante un sensor ultrasónico, almacena los datos en **InfluxDB** y los visualiza en **Grafana**, integrando un sistema de alertas automáticas vía **Telegram**.

## Sofware y herramientas utilizadas
* **Hardware:** Arduino + Sensor Ultrasonico HC-SR04.
* **Backend:** Python (Serial para lectura, InfluxDB-Client para persistencia).
* **Base de Datos:** InfluxDB Cloud/Local.
* **Visualización:** Grafana.
* **Alertas:** Telegram Bot API.
* **Red:** Tailscale (para conexión remota segura).

## Cómo funciona?
1. El Arduino envía la distancia por puerto serial.
2. El script de Python procesa el JSON y lo inyecta en InfluxDB.
3. Grafana evalúa los umbrales: si la distancia es < 20cm, se dispara una alerta.
4. El Bot de Telegram notifica instantáneamente al usuario.
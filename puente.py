import serial
import time
import json
from influxdb_client import InfluxDBClient, Point, WritePrecision
from influxdb_client.client.write_api import SYNCHRONOUS

# === CONFIGURACION ===
PORT = 'COM5'                
BAUD = 9600
TOKEN = "ztnH-aeP_hi6Tv5TEN6ZreGe7RsNnYyW0sVTarrwRYHRUbryRHbcMwbokBMIgUCjYb4VcC-uwh7TBbmqPZzcRw=="     
ORG = "mis-datos"           
BUCKET = "sensores-arduino"  
URL_INFLUX = "http://100.79.169.110:8086" 

client = InfluxDBClient(url=URL_INFLUX, token=TOKEN, org=ORG)
write_api = client.write_api(write_options=SYNCHRONOUS)

def conectar_serial():
    try:
        ser = serial.Serial(PORT, BAUD, timeout=1)
        time.sleep(2) 
        print(f"Conectado exitosamente al puerto {PORT}")
        return ser
    except Exception as e:
        print(f"Error al conectar al puerto serial: {e}")
        return None

ser = conectar_serial()

print("Iniciando puente de datos JSON -> InfluxDB...")

if ser:
    ser.reset_input_buffer()
    print("Buffer limpiado. Esperando JSON limpio")
    try:
        while True:
            if ser.in_waiting > 0:
                line = ser.readline().decode('utf-8').strip()
               
                if line:
                    try:
                        datos = json.loads(line)
                       
                       
                        valor = float(datos["valor"])
                       
                        #Crear el punto para InfluxDB
                        point = Point("distancia") \
                            .tag("dispositivo", "arduino_casa") \
                            .field("valor", valor)
                       
                        #Enviar a la base de datos
                        write_api.write(bucket=BUCKET, record=point)
                       
                        print(f"Dato procesado: {valor} cm -> ¡ENVIADO Y CONFIRMADO!")
                       
                    except json.JSONDecodeError:
                        print(f"Línea no es un JSON válido (saltando): {line}")
                    except KeyError:
                        print(f"El JSON no contiene la clave 'valor': {line}")
                    except Exception as e:
                        print(f"Error al enviar a InfluxDB: {e}")
                       
            time.sleep(0.1)
           
    except KeyboardInterrupt:
        print("\nDeteniendo el script...")
    finally:
        ser.close()
        client.close()
else:
    print("No se pudo iniciar el script. Revisa la conexión del Arduino.")
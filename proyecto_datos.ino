const int pinTrig = 9;   
const int pinEcho = 10;  

void setup() {
  // Iniciamos la comunicación con el ordenador a 9600 baudios
  Serial.begin(9600);
 
  // Configuramos el Trig como salida y el Echo como entrada
  pinMode(pinTrig, OUTPUT);
  pinMode(pinEcho, INPUT);
}

void loop() {
  long duracion;
  int distancia;

  // Paso 1: Lanzar un pulso de sonido
  digitalWrite(pinTrig, LOW);
  delayMicroseconds(2);
  digitalWrite(pinTrig, HIGH);
  delayMicroseconds(10);
  digitalWrite(pinTrig, LOW);

  // Medir cuánto tarda en volver el sonido
  duracion = pulseIn(pinEcho, HIGH);

  //Calcular la distancia (Velocidad del sonido / 2)
  distancia = duracion * 0.034 / 2;

  //Enviar el dato al puerto USB en formato JSON
  Serial.print("{\"sensor\":\"distancia\", \"valor\":");
  Serial.print(distancia);
  Serial.println("}");

  // Esperar 1 segundo antes de la siguiente medida para no saturar
  delay(1000);
}
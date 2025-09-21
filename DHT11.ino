#include "DHT.h"

#define DHTPIN 2      // Pin digitale dove è collegato il sensore
#define DHTTYPE DHT11 // Cambia in DHT22 se usi quello

DHT dht(DHTPIN, DHTTYPE);

void setup() {
  Serial.begin(9600); // Serial per comunicazione con Python
  dht.begin();
}

void loop() {
  // Legge umidità e temperatura
  float h = dht.readHumidity();
  float t = dht.readTemperature(); // °C

  if (isnan(h) || isnan(t)) {
    Serial.println("ERROR"); // se fallisce la lettura
  } else {
    // Invia i valori come CSV: temperatura,umidità
    Serial.print(t);
    Serial.print(",");
    Serial.println(h);
  }

  delay(2000); // legge ogni 2 secondi
}

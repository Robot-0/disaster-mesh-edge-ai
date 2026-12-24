#include <ArduinoJson.h>

// ======================================================
// CONFIGURATION: Set this for each node instance
// Options: "NODE_01", "NODE_02", "NODE_03"
// ======================================================
#define NODE_ID "NODE_01" 

unsigned long seqNumber = 0;

void setup() {
  Serial.begin(115200);
  delay(1000);
  Serial.println("==========================================");
  Serial.print("  ESP32 MESH NODE INITIALIZED: ");
  Serial.println(NODE_ID);
  Serial.println("==========================================");
}

void loop() {
  seqNumber++;

  // Simulated telemetry sensor data
  float temperature = 24.0 + random(-15, 35) / 10.0;
  float humidity = 45.0 + random(-100, 100) / 10.0;
  int gasRaw = random(200, 480);                     // MQ-2 Gas sensor ADC reading
  float vBatt = 3.7 + random(-3, 4) / 10.0;          // Battery Voltage
  
  // TinyML / On-node Risk Classifier code (0 = Normal, 1 = Moderate, 2 = High)
  int riskCode = 0;
  if (gasRaw > 400 || temperature > 32.0) {
    riskCode = 2; // High Risk
  } else if (gasRaw > 300 || temperature > 28.0) {
    riskCode = 1; // Moderate Risk
  }

  // Construct JSON document
  StaticJsonDocument<256> doc;
  doc["node_id"] = NODE_ID;
  doc["seq"] = seqNumber;
  doc["temp"] = temperature;
  doc["humidity"] = humidity;
  doc["gas_raw"] = gasRaw;
  doc["v_batt"] = vBatt;
  doc["risk_code"] = riskCode;

  // Print JSON over Serial stream
  serializeJson(doc, Serial);
  Serial.println(); // Send newline delimiter

  delay(3000); // Transmission interval (3 seconds)
}
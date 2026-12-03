// ESP32 From Zero - Episode 13 challenge: remember the highest and lowest temperature  [v3 2026-12-04, no OLED]
// Same as weather_station, plus two new variables: the warmest and the coldest reading since power-on.
// They appear on the phone page and in the Serial Monitor.
//
// Parts (starter kit, no screen needed):
//   DHT11 module: + (VCC) -> 3V3, - (GND) -> GND, out (S / DATA) -> GPIO 4
//   RGB LED red / green / blue legs -> 220 ohm each -> GPIO 25 / 26 / 27, longest leg -> GND
// How to use: upload, join the Wi-Fi "PinByPin-Weather" on your phone (password below), open http://192.168.4.1
// Libraries: "DHT sensor library" (Adafruit) + "Adafruit Unified Sensor".

#include <WiFi.h>
#include <WebServer.h>
#include <DHT.h>

const char* WIFI_NAME = "PinByPin-Weather";
const char* WIFI_PASSWORD = "esp32lab";   // at least 8 characters, change it to your own

const int DHT_PIN = 4;
const int RED_PIN = 25;
const int GREEN_PIN = 26;
const int BLUE_PIN = 27;
const unsigned long READ_EVERY_MS = 2000; // the DHT11 can only answer once every ~2 seconds

DHT dht(DHT_PIN, DHT11);                  // which pin, which sensor model
WebServer server(80);

float temperature = NAN;                  // NAN = "no answer yet"
float humidity = NAN;
unsigned long lastRead = 0;
float highest = -100;                     // start impossibly low, so the first reading wins
float lowest = 100;                       // start impossibly high

String comfort() {
  if (isnan(temperature)) return "no answer";
  if (temperature > 27) return "HOT";
  if (temperature < 18) return "COLD";
  if (humidity > 65) return "DAMP";
  if (humidity < 30) return "DRY";
  return "NICE";
}

void setColor(int r, int g, int b) {      // Episode 6
  analogWrite(RED_PIN, r);
  analogWrite(GREEN_PIN, g);
  analogWrite(BLUE_PIN, b);
}

void showComfort() {
  String c = comfort();
  if (c == "NICE") setColor(0, 255, 0);         // green
  else if (c == "HOT") setColor(255, 0, 0);     // red
  else if (c == "COLD") setColor(0, 0, 255);    // blue
  else if (c == "DAMP") setColor(160, 0, 255);  // purple
  else if (c == "DRY") setColor(255, 160, 0);   // yellow
  else setColor(0, 0, 0);                       // no answer: off
}

void readSensor() {
  float t = dht.readTemperature();         // degrees Celsius
  float h = dht.readHumidity();            // percent
  if (isnan(t) || isnan(h)) {              // isnan = "is not a number": the sensor didn't answer
    Serial.println("DHT11 did not answer");
    Serial.println("check the data wire on GPIO 4");
    temperature = NAN;
    humidity = NAN;
  } else {
    temperature = t;
    humidity = h;
    if (t > highest) highest = t;          // a new record?
    if (t < lowest) lowest = t;
    Serial.print(t, 1);
    Serial.print(" C   ");
    Serial.print(h, 0);
    Serial.print(" %   max ");
    Serial.print(highest, 1);
    Serial.print("  min ");
    Serial.println(lowest, 1);
  }
  showComfort();
}

void sendPage() {                          // the phone page: a ready template with the values filled in
  String t = isnan(temperature) ? "--" : String(temperature, 1);
  String h = isnan(humidity) ? "--" : String(humidity, 0);
  String page =
    "<!doctype html><html><head><meta name='viewport' content='width=device-width,initial-scale=1'>"
    "<meta http-equiv='refresh' content='5'>"        // the page reloads itself every 5 seconds
    "<title>ESP32 weather</title><style>"
    "body{font-family:sans-serif;background:#0b1220;color:#fff;text-align:center;margin:0;padding:24px}"
    ".v{font-size:72px;font-weight:bold;margin:8px}.l{color:#94a3b8;font-size:20px}"
    "</style></head><body><h1>My room</h1>"
    "<div class='l'>temperature</div><div class='v'>" + t + " &deg;C</div>"
    "<div class='l'>humidity</div><div class='v'>" + h + " %</div>"
    "<h2>" + comfort() + "</h2>"
    "<div class='l'>since power-on: max " + (highest > -100 ? String(highest, 1) : String("--")) +
    " &deg;C &middot; min " + (highest > -100 ? String(lowest, 1) : String("--")) + " &deg;C</div>"
    "</body></html>";
  server.send(200, "text/html", page);
}

void setup() {
  Serial.begin(115200);
  setColor(0, 0, 0);
  dht.begin();                             // wake the sensor up

  WiFi.softAP(WIFI_NAME, WIFI_PASSWORD);   // the board's own Wi-Fi, like Episode 12
  Serial.print("Join the Wi-Fi ");
  Serial.print(WIFI_NAME);
  Serial.print(", then open http://");
  Serial.println(WiFi.softAPIP());
  server.on("/", sendPage);
  server.begin();
}

void loop() {
  server.handleClient();                   // answer the phone

  unsigned long now = millis();
  if (now - lastRead >= READ_EVERY_MS) {   // every 2 seconds, not faster
    lastRead = now;
    readSensor();
  }
}

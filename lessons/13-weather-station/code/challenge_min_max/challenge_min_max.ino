// ESP32 From Zero - Episode 13 challenge: remember the highest and lowest temperature  [DRAFT 2026-12-02]
// Same as weather_station, plus two new variables: the warmest and the coldest reading since power-on.
// They appear on the phone page and in a small line on the OLED.
// The DHT11 measures temperature and humidity. The OLED shows a weather card with big numbers and a
// comfort face, and the same values appear on a phone page (the Episode 12 idea) that refreshes by itself.
//
// Parts:
//   DHT11 module: + -> 3V3, - -> GND, out (data) -> GPIO 4                                    (new)
//   OLED SDA -> GPIO 21, SCL -> GPIO 22, VCC -> 3V3                                          (Episode 10)
// How to use: upload, join the Wi-Fi "PinByPin-Weather" on your phone (password below),
// open http://192.168.4.1 - the page updates itself every 5 seconds.
// Libraries: "DHT sensor library" (Adafruit) + "Adafruit Unified Sensor" (installed in this episode),
//            "Adafruit SSD1306" + "Adafruit GFX" (Episode 10).

#include <WiFi.h>
#include <WebServer.h>
#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <DHT.h>

const char* WIFI_NAME = "PinByPin-Weather";
const char* WIFI_PASSWORD = "esp32lab";   // at least 8 characters, change it to your own

const int DHT_PIN = 4;
const unsigned long READ_EVERY_MS = 2000; // the DHT11 can only answer once every ~2 seconds

DHT dht(DHT_PIN, DHT11);                  // which pin, which sensor model
WebServer server(80);
Adafruit_SSD1306 screen(128, 64, &Wire, -1);

float temperature = NAN;                  // NAN = "no answer yet"
float humidity = NAN;
unsigned long lastRead = 0;
float highest = -100;                     // start impossibly low, so the first reading wins
float lowest = 100;                       // start impossibly high

// how does the room feel? a ready rule of thumb, change the numbers if you like
String comfort() {
  if (isnan(temperature)) return "?";
  if (temperature > 27) return "HOT";
  if (temperature < 18) return "COLD";
  if (humidity > 65) return "DAMP";
  if (humidity < 30) return "DRY";
  return "NICE";
}

void drawFace(int x, int y, bool happy) { // ready helper: a small face, smiling or flat
  screen.drawCircle(x, y, 14, SSD1306_WHITE);
  screen.fillCircle(x - 5, y - 4, 2, SSD1306_WHITE);
  screen.fillCircle(x + 5, y - 4, 2, SSD1306_WHITE);
  if (happy) {
    screen.drawLine(x - 6, y + 4, x - 2, y + 7, SSD1306_WHITE);
    screen.drawLine(x - 2, y + 7, x + 2, y + 7, SSD1306_WHITE);
    screen.drawLine(x + 2, y + 7, x + 6, y + 4, SSD1306_WHITE);
  } else {
    screen.drawLine(x - 6, y + 6, x + 6, y + 6, SSD1306_WHITE);
  }
}

void drawCard() {                          // the weather card on the OLED
  screen.clearDisplay();
  screen.setTextColor(SSD1306_WHITE);
  if (isnan(temperature)) {
    screen.setTextSize(1);
    screen.setCursor(0, 0);
    screen.print("no answer from DHT11");
    screen.setCursor(0, 16);
    screen.print("check the data wire");
    screen.setCursor(0, 28);
    screen.print("on GPIO 4");
  } else {
    screen.setTextSize(3);                 // big temperature
    screen.setCursor(0, 2);
    screen.print(temperature, 0);
    screen.setTextSize(1);
    screen.print(" C");
    screen.setTextSize(2);                 // humidity under it
    screen.setCursor(0, 34);
    screen.print(humidity, 0);
    screen.print(" %");
    String c = comfort();
    drawFace(108, 20, c == "NICE");
    screen.setTextSize(1);
    screen.setCursor(108 - c.length() * 3, 42);
    screen.print(c);
  }
  screen.setTextSize(1);
  screen.setCursor(0, 56);
  if (highest > -100) {                    // at least one good reading
    screen.print("max ");
    screen.print(highest, 0);
    screen.print("  min ");
    screen.print(lowest, 0);
  } else {
    screen.print("phone: 192.168.4.1");
  }
  screen.display();
}

void readSensor() {
  float t = dht.readTemperature();         // degrees Celsius
  float h = dht.readHumidity();            // percent
  if (isnan(t) || isnan(h)) {              // isnan = "is not a number": the sensor didn't answer
    Serial.println("DHT11 did not answer");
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
    Serial.println(" %");
  }
  drawCard();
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
  screen.begin(SSD1306_SWITCHCAPVCC, 0x3C);
  dht.begin();                             // wake the sensor up

  WiFi.softAP(WIFI_NAME, WIFI_PASSWORD);   // the board's own Wi-Fi, like Episode 12
  Serial.println(WiFi.softAPIP());
  server.on("/", sendPage);
  server.begin();
  drawCard();
}

void loop() {
  server.handleClient();                   // answer the phone

  unsigned long now = millis();
  if (now - lastRead >= READ_EVERY_MS) {   // every 2 seconds, not faster
    lastRead = now;
    readSensor();
  }
}

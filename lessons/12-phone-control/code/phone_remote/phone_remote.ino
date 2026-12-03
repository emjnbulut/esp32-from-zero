// ESP32 From Zero - Episode 12: Control your ESP32 from your phone (no app, no router)  [v3 2026-12-04, no OLED]
// The board opens its OWN Wi-Fi network and serves a tiny web page. Each button on the page is a link,
// and each link is a command: color buttons for the RGB LED, a "ring" button for the buzzer.
// The page itself shows the last command ("command #3: green"), so you can see the phone talking to the board.
//
// Parts (all from the starter kit, no screen needed):
//   RGB LED red / green / blue legs -> 220 ohm each -> GPIO 25 / 26 / 27, longest leg -> GND   (Episode 6)
//   buzzer: + leg -> GPIO 32, - leg -> GND                                                       (Episode 10)
//     buzzer on a small board with 3 pins? read the labels: S (or I/O) -> GPIO 32, - (GND) -> GND,
//     VCC (if it has one) -> 3V3. Use female-to-male wires from the kit if it does not fit the breadboard.
// How to use: upload, then on your phone open Wi-Fi settings, join "PinByPin-ESP32" (password below),
// and open http://192.168.4.1 in the browser. The Serial Monitor (115200) prints the address and every command.
// Nothing to install: WiFi and WebServer come with the ESP32 board package.

#include <WiFi.h>
#include <WebServer.h>

const char* WIFI_NAME = "PinByPin-ESP32";
const char* WIFI_PASSWORD = "esp32lab";   // at least 8 characters, change it to your own

const int RED_PIN = 25;
const int GREEN_PIN = 26;
const int BLUE_PIN = 27;
const int BUZZER_PIN = 32;

WebServer server(80);                     // port 80 = the normal web port
int commands = 0;                         // how many commands arrived
String status = "ready";                  // the last command, shown at the top of the page

// the whole web page: a ready template, you only change the labels and colors
// %STATUS% is a placeholder: sendPage() puts the last command there
const char PAGE[] PROGMEM = R"HTML(
<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ESP32 remote</title><style>
body{font-family:sans-serif;background:#0b1220;color:#fff;text-align:center;margin:0;padding:24px}
p{color:#7fe8de;font-size:22px;margin:0 0 8px}
a{display:block;margin:14px auto;max-width:320px;padding:22px;border-radius:18px;font-size:26px;
  font-weight:bold;color:#fff;text-decoration:none}
</style></head><body><h1>ESP32 remote</h1><p>%STATUS%</p>
<a href="/color?c=red" style="background:#e5484d">RED</a>
<a href="/color?c=green" style="background:#2fbf71">GREEN</a>
<a href="/color?c=blue" style="background:#3b82f6">BLUE</a>
<a href="/color?c=off" style="background:#334155">OFF</a>
<a href="/ring" style="background:#f59e0b">RING</a>
</body></html>
)HTML";

void setColor(int r, int g, int b) {      // Episode 6
  analogWrite(RED_PIN, r);
  analogWrite(GREEN_PIN, g);
  analogWrite(BLUE_PIN, b);
}

void sendPage() {                          // answer every command with the page again
  String page = PAGE;
  page.replace("%STATUS%", status);
  server.send(200, "text/html", page);
}

void newCommand(String what) {             // count it, remember it for the page, print it
  commands++;
  status = "command #" + String(commands) + ": " + what;
  Serial.println(status);
}

void handleColor() {                       // a link like /color?c=red
  String c = server.arg("c");
  if (c == "red") setColor(255, 0, 0);
  else if (c == "green") setColor(0, 255, 0);
  else if (c == "blue") setColor(0, 0, 255);
  else setColor(0, 0, 0);
  newCommand(c);
  sendPage();
}

void handleRing() {                        // a short doorbell melody on the buzzer (runs once per tap)
  newCommand("ring");
  tone(BUZZER_PIN, 1319, 180);
  delay(200);
  tone(BUZZER_PIN, 1047, 300);
  sendPage();
}

void setup() {
  Serial.begin(115200);
  setColor(0, 0, 0);

  WiFi.softAP(WIFI_NAME, WIFI_PASSWORD);   // the board becomes a tiny Wi-Fi network of its own
  IPAddress ip = WiFi.softAPIP();          // its address, like a house number: 192.168.4.1
  Serial.print("Join the Wi-Fi ");
  Serial.print(WIFI_NAME);
  Serial.print(", then open http://");
  Serial.println(ip);

  server.on("/", sendPage);                // the page itself
  server.on("/color", handleColor);        // each link = one command
  server.on("/ring", handleRing);
  server.begin();
}

void loop() {
  server.handleClient();                   // look for a phone knocking, many times a second
}

// ESP32 From Zero - Episode 15: My drawer screams when someone opens it  [DRAFT 2026-11-24]
// An LDR (light sensor) inside a dark drawer: when the drawer opens, light floods in, the number jumps, and the
// buzzer screams. Two thresholds (not one!) stop the alarm from flickering on and off at the edge. The number of
// openings is kept in Preferences, so you can see "opened 3x while you were away" even after a power cut.
//
// Parts:
//   LDR module AO -> GPIO 35 (input-only, analog), VCC -> 3V3, GND -> GND       (DO not used)
//   passive buzzer + -> GPIO 32, OLED SDA 21 / SCL 22, button GPIO 19 <-> GND   (Episode 10)
// Button: reset the counter (hold 2 s).
// Libraries: "Adafruit SSD1306" + "Adafruit GFX".

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <Preferences.h>

const int LDR_PIN = 35;
const int BUZZER_PIN = 32;
const int BUTTON_PIN = 19;
const bool DARK_IS_HIGH = true;   // many LDR modules give a HIGHER number in the dark: check the Serial Monitor
                                  // with a hand over the sensor, and set false if the number drops instead

// two thresholds = hysteresis: open above OPEN_AT, closed again only below CLOSED_AT
const int OPEN_AT = 1800;
const int CLOSED_AT = 1200;

Adafruit_SSD1306 screen(128, 64, &Wire, -1);
Preferences prefs;
bool isOpen = false;
int lastNote = 0;                         // the note playing now (0 = silent)
int openings = 0;
unsigned long openedAt = 0;
unsigned long buttonDown = 0;
int lastButton = HIGH;
unsigned long lastDraw = 0;

void show(const char* top, String big) {   // same helper as Episode 10
  screen.clearDisplay();
  screen.setTextColor(SSD1306_WHITE);
  screen.setTextSize(1);
  screen.setCursor(0, 0);
  screen.print(top);
  screen.setTextSize(2);
  screen.setCursor(0, 28);
  screen.print(big);
  screen.display();
}

int readLight() {                           // 0 = dark .. 4095 = bright, whatever the module does
  long sum = 0;
  for (int i = 0; i < 8; i++) sum += analogRead(LDR_PIN);   // average 8 looks (Episode 7)
  int raw = sum / 8;
  return DARK_IS_HIGH ? 4095 - raw : raw;
}

void setup() {
  pinMode(BUTTON_PIN, INPUT_PULLUP);
  Serial.begin(115200);
  screen.begin(SSD1306_SWITCHCAPVCC, 0x3C);
  prefs.begin("drawer", false);
  openings = prefs.getInt("openings", 0);
  show("drawer spy", "opened " + String(openings) + "x");
}

void loop() {
  unsigned long now = millis();
  int light = readLight();

  if (!isOpen && light > OPEN_AT) {         // light flooded in: the drawer opened
    isOpen = true;
    openedAt = now;
    openings++;
    prefs.putInt("openings", openings);     // write only when something happened (Episode 10)
    show("DRAWER OPEN!", "opened " + String(openings) + "x");
  } else if (isOpen && light < CLOSED_AT) { // dark again: closed
    isOpen = false;
    show("drawer spy", "opened " + String(openings) + "x");
  }

  int note = 0;                             // scream for 5 s: a fast up-and-down whoop
  if (isOpen && now - openedAt < 5000) note = 1500 + ((now / 20) % 20) * 60;
  if (note != lastNote) {                   // call tone() only when the note changes:
    lastNote = note;                        // thousands of calls a second crash the ESP32
    if (note) tone(BUZZER_PIN, note);
    else noTone(BUZZER_PIN);
  }

  if (now - lastDraw >= 500) {              // the light number for tuning, twice a second
    lastDraw = now;
    Serial.printf("light %d  (open above %d, closed below %d)\n", light, OPEN_AT, CLOSED_AT);
  }

  int b = digitalRead(BUTTON_PIN);          // hold 2 s: reset the counter
  if (b == LOW && lastButton == HIGH) buttonDown = now;
  if (b == LOW && buttonDown && now - buttonDown >= 2000) {
    openings = 0;
    prefs.putInt("openings", 0);
    show("counter reset", "opened 0x");
    buttonDown = 0;                         // only once per hold
  }
  if (b == HIGH) buttonDown = 0;
  lastButton = b;
}

// ESP32 From Zero - Episode 11: Motion Alarm, bench version WITHOUT the OLED screen
// Messages go to the Serial Monitor (115200) instead of the screen, plus extra beeps so you can use it without a PC.
//   PIR    OUT -> GPIO 33, VCC -> 5V (VIN), GND -> GND
//   button GPIO 19 <-> GND (internal pull-up)
//   passive buzzer + -> GPIO 32, - -> GND
// Beeps:  1 short beep   = warm-up done, ready to arm
//         tick each second = 10 s to leave the room
//         2 rising beeps = ARMED
//         siren          = intruder! (button stops it)
//         1 low beep     = alarm off

const int PIR_PIN = 33;
const int BUTTON_PIN = 19;
const int BUZZER_PIN = 32;

const unsigned long WARMUP_MS = 30000;   // the PIR needs ~30 s after power-on
const unsigned long GRACE_MS = 10000;    // time to leave the room after arming
const unsigned long SIREN_MS = 15000;    // the siren stops by itself after 15 s

// 0 = warming up, 1 = off, 2 = leaving (countdown), 3 = armed, 4 = alarm!
int state = 0;
unsigned long stateStart = 0;
unsigned long lastMotion = 0;
int caught = 0;
int lastNote = 0;                        // the siren note playing now (0 = silent)

unsigned long lastTick = 99;
int lastButton = HIGH;
unsigned long lastChange = 0;

void show(String top, String big) {      // was the screen, now one line in the Serial Monitor
  Serial.println(top + " | " + big);
}

void goTo(int newState, unsigned long now) {
  state = newState;
  stateStart = now;
}

String ago(unsigned long ms) {
  unsigned long s = ms / 1000;
  if (s < 60) return String(s) + " s ago";
  if (s < 3600) return String(s / 60) + " min ago";
  return String(s / 3600) + " h ago";
}

bool buttonPressed(unsigned long now) {
  int b = digitalRead(BUTTON_PIN);
  bool pressed = false;
  if (b != lastButton && now - lastChange > 50) {
    lastChange = now;
    lastButton = b;
    pressed = (b == LOW);
  }
  return pressed;
}

void alarmOff(unsigned long now) {
  noTone(BUZZER_PIN);
  lastNote = 0;
  tone(BUZZER_PIN, 800, 150);
  if (lastMotion == 0) show("press to arm", "OFF");
  else show("seen " + String(caught) + "x, last:", ago(now - lastMotion));
  goTo(1, now);
}

void setup() {
  pinMode(PIR_PIN, INPUT);
  pinMode(BUTTON_PIN, INPUT_PULLUP);
  Serial.begin(115200);
  show("motion alarm", "warming.. (30 s)");
}

void loop() {
  unsigned long now = millis();
  bool pressed = buttonPressed(now);
  bool motion = digitalRead(PIR_PIN) == HIGH;
  unsigned long inState = now - stateStart;

  if (state == 0) {                              // warming up: ignore the PIR for 30 s
    if (now >= WARMUP_MS) {
      show("press to arm", "READY");
      tone(BUZZER_PIN, 1500, 120);
      goTo(1, now);
    }
  } else if (state == 1) {                       // off: wait for the button
    if (pressed) {
      lastTick = 99;
      goTo(2, now);
    }
  } else if (state == 2) {                       // leaving: 10 s countdown, a tick every second
    unsigned long left = (GRACE_MS - inState + 999) / 1000;
    if (left != lastTick) {
      lastTick = left;
      show("leave the room!", String(left) + " s");
      tone(BUZZER_PIN, 2000, 30);
    }
    if (pressed) {
      alarmOff(now);
    } else if (inState >= GRACE_MS) {
      show("guarding...", "ARMED");
      tone(BUZZER_PIN, 1200, 100);
      delay(150);
      tone(BUZZER_PIN, 1800, 100);
      goTo(3, millis());
    }
  } else if (state == 3) {                       // armed: wait for the PIR
    if (motion) {
      lastMotion = now;
      caught++;
      show("motion detected!", "INTRUDER #" + String(caught));
      goTo(4, now);
    } else if (pressed) {
      alarmOff(now);
    }
  } else if (state == 4) {                       // alarm: two-tone siren until the button or 15 s
    if (motion) lastMotion = now;
    int note = (inState / 250) % 2 ? 2600 : 1800;   // switch the note every quarter second
    if (note != lastNote) {                          // call tone() only when the note changes:
      lastNote = note;                               // thousands of calls a second crash the ESP32
      tone(BUZZER_PIN, note);
    }
    if (pressed || inState >= SIREN_MS) alarmOff(now);
  }
}
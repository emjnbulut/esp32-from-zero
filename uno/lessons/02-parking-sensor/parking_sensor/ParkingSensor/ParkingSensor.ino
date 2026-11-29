// Arduino Made Simple #2 - Parking Sensor
// HC-SR04 measures distance ~15 times per second.
// Green (> 50 cm), yellow + faster beeps (20-50 cm), red + continuous tone (< 20 cm).

const int TRIG_PIN = 9;
const int ECHO_PIN = 10;
const int BUZZER_PIN = 8;
const int GREEN_LED_PIN = 4;
const int YELLOW_LED_PIN = 3;
const int RED_LED_PIN = 2;

const int FAR_CM = 50;
const int CLOSE_CM = 20;
const int OUT_OF_RANGE_CM = 999;
const unsigned long ECHO_TIMEOUT_US = 30000;   // 30 ms timeout (~5 m max)

const unsigned long MEASURE_INTERVAL_MS = 65;  // ~15 measurements per second
const int TONE_HZ = 1000;
const unsigned long BEEP_ON_MS = 70;
const int SLOW_BEEP_MS = 600;                  // beep interval at 50 cm
const int FAST_BEEP_MS = 150;                  // beep interval at 20 cm

int distanceCm = OUT_OF_RANGE_CM;
unsigned long lastMeasureMs = 0;
unsigned long lastBeepMs = 0;
bool buzzerOn = false;
bool continuousTone = false;

int measureDistanceCm() {
  // Send a 10 microsecond HIGH pulse on TRIG to start a measurement.
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);

  unsigned long duration = pulseIn(ECHO_PIN, HIGH, ECHO_TIMEOUT_US);
  if (duration == 0) {
    return OUT_OF_RANGE_CM;                    // no echo -> treat as far away
  }
  return duration / 58;
}

void setLeds(bool green, bool yellow, bool red) {
  digitalWrite(GREEN_LED_PIN, green);
  digitalWrite(YELLOW_LED_PIN, yellow);
  digitalWrite(RED_LED_PIN, red);
}

void setup() {
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  pinMode(BUZZER_PIN, OUTPUT);
  pinMode(GREEN_LED_PIN, OUTPUT);
  pinMode(YELLOW_LED_PIN, OUTPUT);
  pinMode(RED_LED_PIN, OUTPUT);
  digitalWrite(TRIG_PIN, LOW);

  distanceCm = measureDistanceCm();
  lastMeasureMs = millis();
}

void loop() {
  unsigned long now = millis();

  // Read distance regularly without blocking the beep timer.
  if (now - lastMeasureMs >= MEASURE_INTERVAL_MS) {
    lastMeasureMs = now;
    distanceCm = measureDistanceCm();
  }

  // Far (> 50 cm) or out of range: green LED on, buzzer silent.
  if (distanceCm > FAR_CM) {
    setLeds(HIGH, LOW, LOW);
    if (buzzerOn || continuousTone) {
      noTone(BUZZER_PIN);
      buzzerOn = false;
      continuousTone = false;
    }
  // Middle (20-50 cm): yellow LED on, beep faster as distance shrinks.
  } else if (distanceCm >= CLOSE_CM) {
    setLeds(LOW, HIGH, LOW);
    continuousTone = false;
    unsigned long beepInterval = map(distanceCm, FAR_CM, CLOSE_CM, SLOW_BEEP_MS, FAST_BEEP_MS);

    if (buzzerOn && (now - lastBeepMs >= BEEP_ON_MS)) {
      noTone(BUZZER_PIN);
      buzzerOn = false;
    }
    if (!buzzerOn && (now - lastBeepMs >= beepInterval)) {
      lastBeepMs = now;
      tone(BUZZER_PIN, TONE_HZ);
      buzzerOn = true;
    }
  // Close (< 20 cm): red LED on, continuous tone.
  } else {
    setLeds(LOW, LOW, HIGH);
    if (!continuousTone) {
      tone(BUZZER_PIN, TONE_HZ);
      buzzerOn = true;
      continuousTone = true;
    }
  }
}

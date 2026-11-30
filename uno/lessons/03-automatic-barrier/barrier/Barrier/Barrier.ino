// Arduino Made Simple #3 - Automatic Barrier
// HC-SR04 (pins 9/10, digital I/O only - fine with Servo on Timer 1),
// SG90 servo on pin 6, green LED on pin 4, red LED on pin 2.
#include <Servo.h>

const int TRIG_PIN = 9;
const int ECHO_PIN = 10;
const int SERVO_PIN = 6;
const int GREEN_LED_PIN = 4;
const int RED_LED_PIN = 2;

const int CLOSED_ANGLE = 0;
const int OPEN_ANGLE = 90;
const int OPEN_BELOW_CM = 15;                 // open when closer than 15 cm
const int CLOSE_ABOVE_CM = 20;                // close only above 20 cm (hysteresis)
const int OUT_OF_RANGE_CM = 999;
const unsigned long ECHO_TIMEOUT_US = 30000;  // 30 ms timeout (~5 m max)

const unsigned long MEASURE_INTERVAL_MS = 65; // ~15 measurements per second
const unsigned long SERVO_STEP_MS = 10;       // 1 degree every 10 ms (~0.9 s sweep)
const unsigned long CLOSE_DELAY_MS = 2000;    // wait 2 s after object leaves

Servo barrierServo;

int distanceCm = OUT_OF_RANGE_CM;
bool barrierOpen = false;
int currentAngle = CLOSED_ANGLE;
unsigned long lastMeasureMs = 0;
unsigned long lastStepMs = 0;
unsigned long lastObjectMs = 0;

int measureDistanceCm() {
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);

  unsigned long duration = pulseIn(ECHO_PIN, HIGH, ECHO_TIMEOUT_US);
  if (duration == 0) {
    return OUT_OF_RANGE_CM;
  }
  return duration / 58;
}

void updateLeds(bool openState) {
  digitalWrite(GREEN_LED_PIN, openState ? HIGH : LOW);
  digitalWrite(RED_LED_PIN, openState ? LOW : HIGH);
}

void setup() {
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  pinMode(GREEN_LED_PIN, OUTPUT);
  pinMode(RED_LED_PIN, OUTPUT);
  digitalWrite(TRIG_PIN, LOW);

  barrierServo.write(CLOSED_ANGLE);
  barrierServo.attach(SERVO_PIN);
  updateLeds(false);
}

void loop() {
  unsigned long now = millis();

  // Measure distance about 15 times per second.
  if (now - lastMeasureMs >= MEASURE_INTERVAL_MS) {
    lastMeasureMs = now;
    distanceCm = measureDistanceCm();
  }

  // Decide if the barrier should be open or closed (with hysteresis).
  if (distanceCm < OPEN_BELOW_CM) {
    barrierOpen = true;
    lastObjectMs = now;
  } else if (barrierOpen) {
    if (distanceCm <= CLOSE_ABOVE_CM) {
      lastObjectMs = now;                      // still inside 20 cm -> keep open
    } else if (now - lastObjectMs >= CLOSE_DELAY_MS) {
      barrierOpen = false;
    }
  }

  updateLeds(barrierOpen);

  // Move the servo smoothly: 1 degree every 10 ms toward the target angle.
  int targetAngle = barrierOpen ? OPEN_ANGLE : CLOSED_ANGLE;
  if (now - lastStepMs >= SERVO_STEP_MS) {
    lastStepMs = now;
    if (currentAngle < targetAngle) {
      currentAngle++;
      barrierServo.write(currentAngle);
    } else if (currentAngle > targetAngle) {
      currentAngle--;
      barrierServo.write(currentAngle);
    }
  }
}

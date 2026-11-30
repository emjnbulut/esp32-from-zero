// Arduino Made Simple #3 (Step 1) - sweep an SG90 servo with Servo.write().
#include <Servo.h>

const int SERVO_PIN = 6;
const int STEP_DELAY_MS = 600;

Servo barrierServo;

void setup() {
  barrierServo.write(0);         // start at 0 deg before enabling pulses
  barrierServo.attach(SERVO_PIN);
}

void loop() {
  barrierServo.write(0);
  delay(STEP_DELAY_MS);
  barrierServo.write(90);
  delay(STEP_DELAY_MS);
  barrierServo.write(180);
  delay(STEP_DELAY_MS);
  barrierServo.write(90);
  delay(STEP_DELAY_MS);
  barrierServo.write(0);
  delay(STEP_DELAY_MS);
}

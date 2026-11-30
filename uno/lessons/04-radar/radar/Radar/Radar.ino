// Arduino Made Simple #4 - Sweep Radar
// SG90 servo (pin 6) sweeps HC-SR04 (TRIG 9, ECHO 10) from 15 to 165 degrees and back.
// Sends "angle:<deg>,distance:<cm>" over Serial (9600 baud) for PC readers and IDE 2 Serial Plotter.
#include <Servo.h>

const int TRIG_PIN = 9;
const int ECHO_PIN = 10;
const int SERVO_PIN = 6;

const int MIN_ANGLE = 15;
const int MAX_ANGLE = 165;
const int STEP_DELAY_MS = 30;
const unsigned long ECHO_TIMEOUT_US = 30000;  // 30 ms timeout (~5 m max)

Servo radarServo;

int measureDistanceCm() {
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);

  unsigned long duration = pulseIn(ECHO_PIN, HIGH, ECHO_TIMEOUT_US);
  if (duration == 0) {
    return 0;                                 // 0 means no echo within timeout
  }
  return duration / 58;
}

void scanAngle(int angle) {
  radarServo.write(angle);
  delay(STEP_DELAY_MS);                       // let the servo reach this angle
  int distanceCm = measureDistanceCm();

  Serial.print("angle:");
  Serial.print(angle);
  Serial.print(",distance:");
  Serial.println(distanceCm);
}

void setup() {
  Serial.begin(9600);
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  digitalWrite(TRIG_PIN, LOW);

  radarServo.write(MIN_ANGLE);
  radarServo.attach(SERVO_PIN);
}

void loop() {
  // Sweep forward from 15 to 165 degrees.
  for (int angle = MIN_ANGLE; angle <= MAX_ANGLE; angle++) {
    scanAngle(angle);
  }
  // Sweep back from 164 down to 16 degrees so endpoints are not repeated.
  for (int angle = MAX_ANGLE - 1; angle > MIN_ANGLE; angle--) {
    scanAngle(angle);
  }
}

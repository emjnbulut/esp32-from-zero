// Servo SG90 test: sweep 0 -> 90 -> 180 degrees on D9.
#include <Servo.h>

Servo s;

void setup() {
  s.attach(9);
  s.write(0);
  delay(500);
  s.write(90);
  delay(500);
  s.write(180);
  delay(500);
}

void loop() {}

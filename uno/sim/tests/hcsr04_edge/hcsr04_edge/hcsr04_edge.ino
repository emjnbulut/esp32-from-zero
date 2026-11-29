// HC-SR04 edge cases: <10 us trigger ignored, out-of-range (>400 cm) ~38 ms echo, re-trigger while busy ignored.
const int TRIG = 9;
const int ECHO = 10;

void trigPulse12us() {
  digitalWrite(TRIG, HIGH);
  delayMicroseconds(12);
  digitalWrite(TRIG, LOW);
}

void setup() {
  Serial.begin(9600);
  pinMode(TRIG, OUTPUT);
  pinMode(ECHO, INPUT);
  digitalWrite(TRIG, LOW);
  delay(5);

  // Short pulse (~3.5 us < 10 us): must not trigger ECHO.
  digitalWrite(TRIG, HIGH);
  digitalWrite(TRIG, LOW);
  delay(60);

  // Valid trigger at out-of-range distance (500 cm > 400 cm) -> ~38 ms echo.
  trigPulse12us();
  delay(10);
  // Re-trigger while 38 ms echo is still active: must be ignored.
  trigPulse12us();
}

void loop() {}

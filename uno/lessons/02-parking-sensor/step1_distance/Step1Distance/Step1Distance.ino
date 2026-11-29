// Arduino Made Simple #2 (Step 1) - measure distance in cm with HC-SR04.
// Open Tools > Serial Monitor and set it to 9600 baud.

const int TRIG_PIN = 9;
const int ECHO_PIN = 10;
const unsigned long ECHO_TIMEOUT_US = 30000;  // 30 ms timeout (~5 m max)
const unsigned long READ_INTERVAL_MS = 200;

void setup() {
  Serial.begin(9600);
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  digitalWrite(TRIG_PIN, LOW);
}

void loop() {
  // Send a 10 microsecond HIGH pulse on TRIG to start a measurement.
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);

  // Measure how long ECHO stays HIGH, then convert microseconds to cm.
  unsigned long duration = pulseIn(ECHO_PIN, HIGH, ECHO_TIMEOUT_US);
  if (duration == 0) {
    Serial.println("Out of range");
  } else {
    int distanceCm = duration / 58;
    Serial.print("Distance: ");
    Serial.print(distanceCm);
    Serial.println(" cm");
  }

  delay(READ_INTERVAL_MS);
}

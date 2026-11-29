// HC-SR04 test: trigger D9, measure ECHO pulse on D10 with pulseIn(), print integer cm over Serial.
const int TRIG = 9;
const int ECHO = 10;

void setup() {
  Serial.begin(9600);
  pinMode(TRIG, OUTPUT);
  pinMode(ECHO, INPUT);
  digitalWrite(TRIG, LOW);
  delay(2);
}

void loop() {
  digitalWrite(TRIG, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG, LOW);
  unsigned long dur = pulseIn(ECHO, HIGH, 45000UL);
  long cm = (dur + 29) / 58;
  Serial.println(cm);
  delay(250);
}

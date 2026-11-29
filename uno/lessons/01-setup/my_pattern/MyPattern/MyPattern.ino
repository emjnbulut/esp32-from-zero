// Arduino Made Simple #1 - change the numbers, make it yours: a heartbeat.
// Two quick beats, then a rest. Only the delay() numbers changed from Blink.
void setup() {
  pinMode(LED_BUILTIN, OUTPUT);
}

void loop() {
  digitalWrite(LED_BUILTIN, HIGH);  // beat 1
  delay(100);
  digitalWrite(LED_BUILTIN, LOW);
  delay(150);
  digitalWrite(LED_BUILTIN, HIGH);  // beat 2
  delay(100);
  digitalWrite(LED_BUILTIN, LOW);
  delay(650);                       // rest - one beat lasts exactly 1 second
}

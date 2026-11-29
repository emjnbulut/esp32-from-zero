// Buzzer tone() test: 1000 Hz on D8 for 600 ms, then silent.
void setup() {
  tone(8, 1000);
  delay(600);
  noTone(8);
}

void loop() {}

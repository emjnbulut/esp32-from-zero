// Sim self-test: blink D13, PWM 50% on D9, button on D2 (pullup) mirrors to D12, A0 printed.
void setup() {
  Serial.begin(9600);
  pinMode(13, OUTPUT); pinMode(12, OUTPUT); pinMode(2, INPUT_PULLUP);
  analogWrite(9, 128);
  Serial.println("Hello Uno");
}
unsigned long lastBlink = 0, lastPrint = 0; bool on = false;
void loop() {
  if (millis() - lastBlink >= 500) { lastBlink = millis(); on = !on; digitalWrite(13, on); }
  digitalWrite(12, digitalRead(2) == LOW);
  if (millis() - lastPrint >= 1000) { lastPrint = millis(); Serial.print("A0="); Serial.println(analogRead(A0)); }
}

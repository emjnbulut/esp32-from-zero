// Arduino Made Simple #1 - the official Blink example (File > Examples > 01.Basics > Blink).
// The built-in LED is on pin 13 on the UNO R3 (LED_BUILTIN).
void setup() {
  pinMode(LED_BUILTIN, OUTPUT);     // pin 13 becomes an output
}

void loop() {
  digitalWrite(LED_BUILTIN, HIGH);  // LED on
  delay(1000);                      // wait one second
  digitalWrite(LED_BUILTIN, LOW);   // LED off
  delay(1000);                      // wait one second
}

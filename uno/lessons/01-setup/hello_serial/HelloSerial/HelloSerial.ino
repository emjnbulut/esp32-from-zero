// Arduino Made Simple #1 - the board talks back.
// Open Tools > Serial Monitor and set it to 9600 baud.
int count = 0;

void setup() {
  Serial.begin(9600);                   // same speed as the Serial Monitor
  Serial.println("Hello! I am your Arduino.");
}

void loop() {
  count = count + 1;
  Serial.print("Seconds awake: ");
  Serial.println(count);
  delay(1000);
}

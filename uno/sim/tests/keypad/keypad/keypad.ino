// 4x4 matrix keypad test using a minimal matrix scan (Keypad library is not installed).
const int ROWS[4] = {9, 8, 7, 6};
const int COLS[4] = {5, 4, 3, 2};
const char KEYS[4][4] = {
  {'1', '2', '3', 'A'},
  {'4', '5', '6', 'B'},
  {'7', '8', '9', 'C'},
  {'*', '0', '#', 'D'}
};

char lastKey = 0;

char scanKey() {
  for (int r = 0; r < 4; r++) {
    pinMode(ROWS[r], OUTPUT);
    digitalWrite(ROWS[r], LOW);
    char found = 0;
    for (int c = 0; c < 4; c++) {
      if (digitalRead(COLS[c]) == LOW) {
        found = KEYS[r][c];
        break;
      }
    }
    pinMode(ROWS[r], INPUT);
    if (found) return found;
  }
  return 0;
}

void setup() {
  Serial.begin(9600);
  for (int r = 0; r < 4; r++) pinMode(ROWS[r], INPUT);
  for (int c = 0; c < 4; c++) pinMode(COLS[c], INPUT_PULLUP);
}

void loop() {
  char k = scanKey();
  if (k != 0 && k != lastKey) {
    Serial.print(k);
  }
  lastKey = k;
  delay(20);
}

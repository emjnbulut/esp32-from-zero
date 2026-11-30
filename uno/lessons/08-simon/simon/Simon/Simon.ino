// Arduino Made Simple #8 - Simon Memory Game
// 4 LEDs: red=2, yellow=3, green=4, blue=5 (220 ohm resistors).
// 4 buttons: pins 8, 9, 10, 11 to GND (INPUT_PULLUP, LOW when pressed).
// Passive buzzer: pin 12 (tone()).
// For deterministic automated testing, define TEST_SEED or fix A0 in scenario.json.

const int NUM_COLORS = 4;
const int LED_PINS[NUM_COLORS] = {2, 3, 4, 5};
const int BTN_PINS[NUM_COLORS] = {8, 9, 10, 11};
const char* COLOR_NAMES[NUM_COLORS] = {"Red", "Yellow", "Green", "Blue"};
// Harmonious A-major triad tones inspired by the classic Simon notes (E, A, C#, E).
const int TONES_HZ[NUM_COLORS] = {440, 554, 330, 659};

const int BUZZER_PIN = 12;
const int FAIL_TONE_HZ = 150;
const int FAIL_TONE_MS = 400;

const int STEP_ON_MS = 400;
const int STEP_GAP_MS = 150;
const int ROUND_PAUSE_MS = 400;
const int DEBOUNCE_MS = 25;
const int FLASH_MS = 150;
const int MAX_SEQUENCE = 32;

int sequence[MAX_SEQUENCE];
int seqLen = 0;

void setAllLeds(int state) {
  for (int i = 0; i < NUM_COLORS; i++) {
    digitalWrite(LED_PINS[i], state);
  }
}

void playStep(int color) {
  digitalWrite(LED_PINS[color], HIGH);
  tone(BUZZER_PIN, TONES_HZ[color]);
  delay(STEP_ON_MS);
  digitalWrite(LED_PINS[color], LOW);
  noTone(BUZZER_PIN);
  delay(STEP_GAP_MS);
}

// Wait for one debounced button press and light its LED + tone until released.
int waitForButton() {
  while (true) {
    for (int i = 0; i < NUM_COLORS; i++) {
      if (digitalRead(BTN_PINS[i]) == LOW) {
        delay(DEBOUNCE_MS);
        if (digitalRead(BTN_PINS[i]) == LOW) {
          digitalWrite(LED_PINS[i], HIGH);
          tone(BUZZER_PIN, TONES_HZ[i]);
          while (digitalRead(BTN_PINS[i]) == LOW) {
            delay(5);
          }
          digitalWrite(LED_PINS[i], LOW);
          noTone(BUZZER_PIN);
          delay(DEBOUNCE_MS);
          return i;
        }
      }
    }
  }
}

void startNewGame() {
  seqLen = 0;
}

void gameOver(int score) {
  tone(BUZZER_PIN, FAIL_TONE_HZ);
  delay(FAIL_TONE_MS);
  noTone(BUZZER_PIN);

  for (int f = 0; f < 3; f++) {
    setAllLeds(HIGH);
    delay(FLASH_MS);
    setAllLeds(LOW);
    delay(FLASH_MS);
  }

  Serial.print("Score: ");
  Serial.println(score);
  delay(500);
  startNewGame();
}

void setup() {
  Serial.begin(9600);
  for (int i = 0; i < NUM_COLORS; i++) {
    pinMode(LED_PINS[i], OUTPUT);
    pinMode(BTN_PINS[i], INPUT_PULLUP);
  }
  pinMode(BUZZER_PIN, OUTPUT);

#ifdef TEST_SEED
  randomSeed(TEST_SEED);
#else
  randomSeed(analogRead(A0));
#endif

  startNewGame();
}

void loop() {
  // Add one random colour (bounds-checked) and show the full sequence.
  if (seqLen < MAX_SEQUENCE) {
    sequence[seqLen] = random(NUM_COLORS);
    seqLen++;
  }

  Serial.print("Round ");
  Serial.print(seqLen);
  Serial.print(": ");
  Serial.println(COLOR_NAMES[sequence[seqLen - 1]]);

  for (int i = 0; i < seqLen; i++) {
    playStep(sequence[i]);
  }

  // Player repeats each step in order.
  for (int i = 0; i < seqLen; i++) {
    int pressed = waitForButton();
    if (pressed != sequence[i]) {
      gameOver(seqLen - 1);
      return;
    }
  }

  delay(ROUND_PAUSE_MS);
}

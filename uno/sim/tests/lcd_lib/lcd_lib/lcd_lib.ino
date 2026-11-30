// Same screen as tests/lcd, but through the real LiquidCrystal_I2C library (Frank de Brabander 1.1.2),
// the way the Ep5 sketch will use it.
#include <Wire.h>
#include <LiquidCrystal_I2C.h>

LiquidCrystal_I2C lcd(0x27, 16, 2);

void setup() {
  lcd.init();
  lcd.backlight();
  lcd.setCursor(0, 0);
  lcd.print("SAFE LOCKED");
  lcd.setCursor(0, 1);
  lcd.print("CODE: ****");
  delay(500);
  lcd.clear();
  lcd.setCursor(0, 0);
  lcd.print("OPEN");
  lcd.setCursor(0, 1);
  lcd.print("DOOR UNLOCKED");
}

void loop() {}

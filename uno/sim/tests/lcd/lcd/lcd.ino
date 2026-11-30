// PCF8574 I2C 16x2 LCD test using Wire (LiquidCrystal_I2C is not installed).
// Mapping: P0=RS, P1=RW, P2=EN, P3=backlight, P4-P7=D4-D7.
#include <Wire.h>

const uint8_t LCD_ADDR = 0x27;
const uint8_t BL = 0x08;
const uint8_t EN = 0x04;
const uint8_t RS = 0x01;

void pcfWrite(uint8_t val) {
  Wire.beginTransmission(LCD_ADDR);
  Wire.write(val | BL);
  Wire.endTransmission();
}

void writeNibble(uint8_t nibble, uint8_t rs) {
  uint8_t b = (nibble & 0xF0) | (rs ? RS : 0);
  pcfWrite(b | EN);
  pcfWrite(b);
}

void lcdSend(uint8_t val, uint8_t rs) {
  writeNibble(val & 0xF0, rs);
  writeNibble((val << 4) & 0xF0, rs);
}

void lcdCmd(uint8_t cmd) { lcdSend(cmd, 0); }
void lcdPrint(const char *s) { while (*s) lcdSend(*s++, 1); }
void lcdSetCursor(uint8_t col, uint8_t row) { lcdCmd(0x80 | ((row ? 0x40 : 0x00) + col)); }

void lcdInit() {
  Wire.begin();
  delay(50);
  writeNibble(0x30, 0); delay(5);
  writeNibble(0x30, 0); delayMicroseconds(150);
  writeNibble(0x30, 0);
  writeNibble(0x20, 0);  // switch HD44780 to 4-bit mode
  lcdCmd(0x28);          // 4-bit, 2 lines, 5x8
  lcdCmd(0x0C);          // display on, cursor off
  lcdCmd(0x01);          // clear
  delay(2);
  lcdCmd(0x06);          // entry mode: increment
}

void setup() {
  lcdInit();
  lcdSetCursor(0, 0);
  lcdPrint("SAFE LOCKED");
  lcdSetCursor(0, 1);
  lcdPrint("CODE: ****");
  delay(500);

  lcdCmd(0x01);          // clear display
  delay(2);
  lcdPrint("TEMP");
  lcdCmd(0x02);          // return home -> cursor back to (0, 0)
  delay(2);
  lcdPrint("OPEN");
  lcdSetCursor(0, 1);
  lcdPrint("DOOR UNLOCKED");
}

void loop() {}

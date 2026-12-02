# Episode 13 — A Weather Station You Can Check from Your Phone

> DRAFT (2 Dec 2026). Both sketches compile (esp32 core 3.3.12, DHT sensor library 1.4.7) but have not been tested on
> a real board yet.

A DHT11 sensor measures the temperature and humidity of your room. The OLED shows a weather card with big numbers and a
little face that smiles when the room feels nice, and your phone shows the same values on a page that refreshes by
itself. Breathe on the sensor and watch the humidity jump from 40 % to 90 %.

**You need:** the DHT11 module from the kit (blue cage, three pins) and the OLED screen from Episode 10.

| Part | Pin |
|---|---|
| DHT11 module `+` / `-` / `out` | 3V3 / GND / **GPIO 4** |
| OLED `SDA` / `SCL` | GPIO 21 / GPIO 22 |

The three-pin module already has the pull-up resistor the data line needs. (A bare four-pin DHT11 needs a 10 kΩ
resistor between data and 3V3.)

## 1. Install your first library

The DHT11 talks over one wire with a fast row of short and long pulses. A **library** is code someone else wrote that
turns those pulses into numbers — like a phrase book for the sensor's language.

Arduino IDE → **Library Manager** → search `DHT sensor library` → install the one **by Adafruit**. When it asks about
**Adafruit Unified Sensor**, choose **Install all**.

## 2. Three lines do the work

```cpp
#include <DHT.h>
DHT dht(4, DHT11);           // which pin, which model

void setup() { dht.begin(); }

float t = dht.readTemperature();   // degrees Celsius
float h = dht.readHumidity();      // percent
```

The DHT11 is a slow talker: it can answer only about **once every 2 seconds**. The sketch uses a `millis()` timer to
ask every 2 s, not faster.

If the sensor does not answer, the value is `NAN` ("not a number"). `isnan(t)` checks exactly that, and the screen
says *no answer* instead of showing a wrong temperature.

## 3. The phone page

Same idea as Episode 12: the board opens its own Wi-Fi (`PinByPin-Weather`, password `esp32lab`) and serves a page at
**192.168.4.1**. One line in the page makes the browser reload it every 5 seconds:

```html
<meta http-equiv='refresh' content='5'>
```

## 4. Common problems

- **"no answer from DHT11":** the data wire is not on GPIO 4, or `+` and `-` are swapped. Check the labels on the module.
- **Temperature a few degrees too high:** the ESP32 warms the air around it. Move the sensor a little away from the
  board. The DHT11 is also a rough sensor: ±2 °C and ±5 % humidity.
- **Readings only every 2 s:** that is normal — asking faster gives the same value or no answer.

## 5. Your turn

Remember the **highest and lowest temperature** since power-on and show them on the phone page (and in a small line on
the OLED). Hint: two new variables, and two `if`s each time a new reading arrives.

## Code

- [`code/weather_station`](code/weather_station/weather_station.ino) — the episode's sketch
- [`code/challenge_min_max`](code/challenge_min_max/challenge_min_max.ino) — challenge solution

Libraries: **DHT sensor library** + **Adafruit Unified Sensor** (new), **Adafruit SSD1306** + **Adafruit GFX**
(Episode 10). `WiFi` and `WebServer` come with the ESP32 core.

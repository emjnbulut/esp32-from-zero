# Episode 12 — Control Your ESP32 from Your Phone (No App, No Router)

> v3 (4 Dec 2026): **no OLED screen** any more (the kit's OLED often comes without soldered pins). The sketch compiles
> (esp32 core 3.3.12, no warnings) but has not been tested on a real board yet.

Your phone becomes a remote control: tap RED and the color LED turns red, tap RING and the buzzer plays a doorbell, and the page
itself shows every command as it arrives (`command #3: green`). No app to install and no home Wi-Fi needed: the board opens its **own** small Wi-Fi network and
serves a tiny web page.

**You need:** nothing new, and no screen. The RGB LED (Episode 6) and the passive buzzer (Episode 10), all on the front
breadboard.

| Part | Pin |
|---|---|
| ESP32 `GND` | blue (−) line of the front breadboard: ground for everything |
| RGB LED red / green / blue leg | 220 Ω → GPIO 25 / 26 / 27 |
| RGB LED longest leg (common cathode) | blue (−) line |
| Buzzer `+` (3-pin buzzer board: `S` or `I/O`) | GPIO 32 |
| Buzzer `−` (3-pin buzzer board: `GND`) | blue (−) line |
| Buzzer board `VCC` (only if it has one) | 3V3 |

Modules whose pins do not fit the breadboard: use the kit's female-to-male wires. Read the labels printed on the module,
not the order in a picture.

## 1. The board opens its own Wi-Fi

```cpp
WiFi.softAP("PinByPin-ESP32", "esp32lab");   // network name, password (8+ characters)
```

The ESP32 becomes an **access point**, like the hotspot on a phone. Your phone joins it in its Wi-Fi settings. Inside that tiny
network the board always has the same address, **192.168.4.1** — think of it as the board's house number.

## 2. A web page where every button is a link

The page is a ready template in the sketch (`PAGE`). You only change labels and colors. `%STATUS%` in it is a placeholder:
`sendPage()` puts the last command there. Each button is a link:

| Button | Link | What the board does |
|---|---|---|
| RED | `/color?c=red` | `setColor(255, 0, 0)` |
| GREEN / BLUE / OFF | `/color?c=green` ... | the same with other colors |
| RING | `/ring` | two notes on the buzzer |

The sketch tells the web server which function answers which link:

```cpp
server.on("/", sendPage);
server.on("/color", handleColor);   // server.arg("c") reads the part after ?c=
server.on("/ring", handleRing);
```

and `loop()` only has one job: look for a phone knocking, many times a second.

```cpp
void loop() {
  server.handleClient();
}
```

## 3. Try it

1. Upload, open the Serial Monitor (115200): it prints `Join the Wi-Fi PinByPin-ESP32, then open http://192.168.4.1`,
   and later one line per command.
2. On the phone: Wi-Fi settings → **PinByPin-ESP32**, password **esp32lab**. The phone may warn "no internet": stay connected.
3. Open the browser and type `192.168.4.1`. Tap the buttons: the line under the title counts your commands.

## 4. Common problems

- **The page does not open:** the phone left the board's network because it has no internet. Turn off mobile data for a moment, or
  choose "stay connected" when the phone asks.
- **Wrong address:** type `192.168.4.1` exactly, without `www` or `https`.
- **Password not accepted:** a Wi-Fi password needs at least 8 characters, otherwise `softAP()` fails silently.

## 5. Your turn

Add a **PARTY** button that cycles through red, green and blue three times. Hint: a new `server.on("/party", ...)` and a new link
in the page.

## Code

- [`code/phone_remote`](code/phone_remote/phone_remote.ino) — the episode's sketch
- [`code/challenge_party`](code/challenge_party/challenge_party.ino) — challenge solution

Nothing to install: `WiFi` and `WebServer` come with the ESP32 core.

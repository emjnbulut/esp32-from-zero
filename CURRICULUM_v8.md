# Curriculum v8 — ESP32 From Zero ends at Episode 18 (creator decision, 2 December 2026)

**Decision (creator, 2 Dec 2026):** the course *ESP32 From Zero* is **18 episodes**, all with the creator's starter kit.
Episode 18 is the season finale (the Smart Room that combines the kit). The bought-module ideas of v7 (old Episodes
19–30: servo, ultrasonic, LED ring, joystick, MPU6050, soil sensor + pump, internet clock, push notifications,
smart-home hub) are **no longer part of the course**: they become **standalone project videos** on the same channel,
in any order and with no fixed schedule, made when the parts are at hand.

Supersedes `CURRICULUM_v7_DRAFT.md` (kept for history; its ordering, pin plan and analogy notes still describe
Episodes 10–18). Release pace: 1 episode per week (creator, 2 Dec 2026).

## Özet (Türkçe)

- **ESP32 From Zero = 18 bölüm.** 1–11 yayında; 12–18 yalnızca kitteki parçalarla: telefon kumandası, hava
  istasyonu, meyve piyanosu, çekmece alarmı, basketbol skorbordu, telefonla fan, final: akıllı oda.
- **Ek malzemeli videolar (servo, ultrasonik, LED halka, joystick, MPU6050, toprak nemi + pompa…) seriden çıktı:**
  bağımsız proje videoları; sıra ve tarih yok, malzeme geldikçe yapılır. Her biri tek başına izlenebilir, başlığında
  "ESP32 From Zero #N" olmaz, gerekirse ilgili kurs bölümüne link verir.
- Haftada 1 bölümle Ep18 yaklaşık **Ocak 2027 ortası**.

## Episodes 1–18 (the course)

| # | Episode | New part(s) | Lesson |
|---|---|---|---|
| 1–9 | published: setup, board + breadboard, blink, buttons + millis, PWM, RGB, analog input, map + level bar, pedestrian crossing | LED, button, pot, RGB LED | lessons/01…09 |
| 10 | I Built a Reflex Game That Remembers Your Record — published | OLED, passive buzzer | lessons/10-reflex-oled |
| 11 | I Built a Motion Alarm That Catches Anyone Sneaking In — published | PIR | lessons/11-motion-alarm |
| 12 | Control Your ESP32 from Your Phone — No App, No Router | Wi-Fi (built in), access-point mode | lessons/12-phone-control |
| 13 | I Built a Weather Station You Can Check from Your Phone | DHT11 | lessons/13-weather-station |
| 14 | I Turned Bananas into a Piano | Touch pins (built in) | lessons/14-fruit-piano |
| 15 | My Drawer Screams When Someone Opens It | LDR module | lessons/15-drawer-spy |
| 16 | I Built a Basketball Scoreboard That Counts Every Shot | IR obstacle sensor | lessons/16-basket-scoreboard |
| 17 | My Phone Switches a Real Fan with an ESP32 | 2-channel 5 V relay | lessons/17-phone-fan |
| 18 | 🏆 Season finale: I Turned My Room into a Smart Room with a $10 Kit | — (milestone: whole kit) | to write |

Full detail per episode (big idea, project, 3D clips, Short) — v7 rows 10–18, unchanged:

| # | Title (EN, result-first; then `\| ESP32 From Zero #N`) | New part(s) | Big idea (plain words · key functions) | Fun project | 3D clips | Project Short (EN + TR) | Kit / buy |
|---|---|---|---|---|---|---|---|
| 10 | **I Built a Reflex Game with a Screen and Sound** *(decided)* | 0.96" OLED SSD1306 (I2C), passive buzzer | A screen is a drawing you prepare, then show; a buzzer plays a pitch; the record is kept in a drawer that survives power-off · `display.clearDisplay()`, `print()`, `display.display()`, `tone()`, `prefs.putULong()` | Reflex Game 2.0: "WAIT…GO!", ms on the OLED, fanfare on a new record, record survives unplugging | macro: OLED pixels light up row by row · X-ray: data dots travel along SDA/SCL · buzzer disc vibrating with sound rings · USB pulled out, record glows in the chip's "drawer" · assembly montage | "Can you beat 180 ms?" / "180 ms'yi geçebilir misin?" | Kit |
| 11 | **I Built a Motion Alarm That Catches Anyone Sneaking In** | HC-SR501 PIR (+15 s active vs passive buzzer) | The sensor does the hard work and only says yes/no; remember *when* it last said yes · `digitalRead()`, `lastMotion = millis()` | Room guard: button arms it, 10 s grace countdown on OLED, siren, "last seen 2 min ago" | PIR dome: lens zones fan out like flashlight beams · warm hand crosses zones, pin goes HIGH · the two trim knobs (time / sensitivity) turning · cutaway: active buzzer has its own beeper inside | "Cookie jar guard" / "Kurabiye kavanozu bekçisi" | Kit |
| 12 | **Control Your ESP32 from Your Phone — No App, No Router** | Wi-Fi (built in), access-point mode | The board opens its own Wi-Fi and serves a tiny web page; each button on the page is a link = a command · `WiFi.softAP()`, `server.on()`, `server.send()`, `server.handleClient()` (page = ready template, viewer edits labels only) | Phone remote: color buttons for the RGB LED, "ring" button for the buzzer, OLED shows the last command | radio ripples from the PCB antenna to a phone · tap → packet flies → LED changes color · zoom on the zig-zag antenna · "192.168.4.1" floating over the board like a house number | "Phone doorbell that plays a melody" / "Telefondan çalan kapı zili" | Kit |
| 13 | **I Built a Weather Station You Can Check from Your Phone** | DHT11 | First library you install yourself; three lines give temperature and humidity; read every 2 s; `isnan()` = sensor didn't answer · `dht.begin()`, `readTemperature()`, `readHumidity()` | OLED weather card (big numbers + comfort face), same values on the Ep 12 phone page with auto-refresh | DHT11 cage opens: humidity plate soaks droplets, thermistor glows · one-wire data pulses · OLED digits counting up · phone and OLED side by side | "Breathe on it: 40% → 90%" / "Nefesinle nemi 90'a çıkar" | Kit |
| 14 | **I Turned Bananas into a Piano** | Touch pins (built in) | Your body is a tiny capacitor: the number drops when you touch; a list of notes = an array · `touchRead()`, `int notes[]`, `tone()` | 3-key fruit piano (pads on 14, 2, 15) that can record and replay 8 notes | finger nears a banana, charge cloud, number on screen drops · array as a row of boxes lighting up as notes play · sound waves from fruit keys · wire entering pin T6 | "A plant that screams when you touch it" / "Dokununca bağıran çiçek" | Kit (+ fruit/foil) |
| 15 | **My Drawer Screams When Someone Opens It** | LDR module | Light becomes a number; two thresholds (hysteresis) stop the flicker · `analogRead(35)`, `if (light > ON) … if (light < OFF)`; counter in Preferences | Drawer spy: alarm + "opened 3× while you were away" on the OLED | dark drawer slides open, light floods the LDR · light graph: one threshold flickers vs two dashed lines calm · resistance squiggle shrinking · buzzer screams | "Night light that fades on at dusk" / "Hava kararınca kendi yanan gece lambası" | Kit |
| 16 | **I Built a Basketball Scoreboard That Counts Every Shot** | IR obstacle sensor | An interrupt is a doorbell instead of checking the door; you never miss a fast ball · `attachInterrupt()`, `volatile`, `IRAM_ATTR` ("just put this word here") | Paper-cup hoop: IR under the rim counts baskets, 30 s round, OLED score, horn, best score saved | ball through hoop breaks the (shown red) IR beam, pin drops LOW · split screen: polling ticks miss the ball, interrupt catches it · scoreboard digits flip | "Piggy bank that counts coins" / "Paraları sayan kumbara" | Kit |
| 17 | **My Phone Switches a Real Fan with an ESP32** | 2-channel 5 V relay | A relay is a switch flipped by a tiny electromagnet; this module is on when the pin is LOW; set HIGH before `pinMode` so it doesn't click at boot · `digitalWrite(RELAY1, LOW)` + Ep 12 page | Phone-controlled USB desk fan with auto-off timer and "auto above 28 °C" (DHT) mode | X-ray: coil energises, field lines, arm snaps over (click) · low-voltage side and load side with a glowing safety gap · phone tap → click → fan spins | "Desk lamp that turns on when you sit down" (PIR + relay) / "Masaya oturunca yanan lamba" | Kit (USB fan/lamp; **5 V loads only**, no mains in S1) |
| 18 | 🏆 **I Turned My Room into a Smart Room with a $10 Kit** | — (milestone: whole kit) | One `loop()`, many timers; OLED pages (`int page`); one phone dashboard for everything | Smart Room v1: weather, light, motion alarm, fan auto, phone dashboard | full assembly montage, every part flies to its breadboard coordinate · desk diorama day → night · OLED pages flipping · live phone dashboard | "Every sensor in my ESP32 kit in 45 s" / "Kitimdeki her sensör 45 saniyede" | Kit (end of kit block) |

## Standalone project videos (outside the course: no order, no dates)

Made when the parts are bought. Each one stands alone (own title, no episode number), assumes a new viewer and links
the course episodes it builds on. Ideas carried over from v7:

| Idea | Part(s) | Project | Buy |
|---|---|---|---|
| I Built a Candy Machine with a $2 Servo | SG90 servo | Candy dispenser: press (or beat your reflex record) → gate opens, candy drops, jingle | Buy $ |
| I Built a Parking Sensor That Beeps Faster as You Get Closer | HC-SR04 ultrasonic | Parking sensor: OLED distance bar, beeps speed up, red zone below 10 cm | Buy $ |
| I Built a Mini Radar with an ESP32 | — (milestone: servo + ultrasonic + OLED) | Radar screen with sweeping beam, fading blips, ping when something is close | Parts of 19–20 |
| I Built an LED Ring with Rainbow Animations | WS2812B 12-LED ring | Focus-timer ring: empties LED by LED, rainbow when done; color picked on the phone page | Buy $$ |
| I Made a Handheld Game on a Tiny Screen | KY-023 joystick | "Dodge": ship moves with the stick, blocks fall, score, high score saved | Buy $ |
| I Built a Tilt-Controlled Marble Game | MPU6050 (on the same I2C wires as the OLED) | Tilt maze: a ball rolls on the OLED, avoid holes; bonus spirit level | Buy $ |
| I Built My Own Game Console with an ESP32 | — (milestone: joystick + MPU + OLED + ring + buzzer) | Console: Dodge, Tilt Maze, Reflex 2.0; ring shows lives | Parts of 22–24 |
| I Built a Clock That Sets Itself from the Internet | Wi-Fi station mode (+ ring as clock face) | Ring clock: hour, minute and second LEDs in 3 colors, date on OLED, buzzer alarm | Kit + ring |
| My ESP32 Sends Notifications to My Phone | Internet push (free ntfy app, `HTTPClient`) | Doorbell / intruder notifier: button or PIR → "Someone's at the door 14:05" | Kit (+ free app) |
| I Built a Plant That Waters Itself | Capacitive soil sensor v1.2 + 5 V mini pump (relay 2) | Self-watering pot: waters when dry, phone push "I just drank", log on OLED | Buy $ (sensor) + $$ (pump + tube) |
| I Built a Smart Home Hub with an ESP32 | — (all) | Hub: ring clock, weather, motion alarm, fan, plant, OLED pages | Kit + bought |
| My Whole Smart Home on My Phone | — (all) | Phone page: live values, fan / alarm / ring color buttons, alarm-temperature setting, alerts | — |

Buy list if all of them are made: SG90 servo, HC-SR04 (3.3–5 V version preferred), WS2812B 12-LED ring, KY-023
joystick, GY-521 MPU6050, capacitive soil sensor v1.2, 5 V mini pump + tube (≈ 12–15 USD). Nothing has to be ordered
for the course itself.

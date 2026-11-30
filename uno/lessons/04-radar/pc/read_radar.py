#!/usr/bin/env python3
"""Minimal PC-side reader for the Episode 4 Arduino radar sketch.

Supports either live Serial via pyserial (--port COM3) or offline parsing (--file sample_radar.txt).
Accepts both "angle:92,distance:37" (IDE 2 Serial Plotter labels) and plain "92,37".
"""
import argparse
import sys


def parse_radar_line(line: str):
    text = line.strip().rstrip(".")
    if not text or "," not in text:
        return None
    parts = text.split(",", 1)
    try:
        angle = int(parts[0].split(":")[-1].strip())
        distance = int(parts[1].split(":")[-1].strip())
    except ValueError:
        return None
    return angle, distance


def iter_lines(args):
    if args.file:
        with open(args.file, encoding="utf-8") as fh:
            for line in fh:
                yield line
        return

    try:
        import serial  # pyserial: pip install pyserial (not required for --file)
    except ImportError:
        print("pyserial is not installed; use --file for offline parsing or install pyserial.", file=sys.stderr)
        sys.exit(1)

    with serial.Serial(args.port, args.baud, timeout=1) as ser:
        while True:
            raw = ser.readline()
            if raw:
                yield raw.decode("utf-8", errors="replace")


def main():
    parser = argparse.ArgumentParser(description="Read angle,distance lines from Arduino Radar.")
    parser.add_argument("--file", help="Read sample radar lines from a text file instead of a serial port.")
    parser.add_argument("--port", default="COM3", help="Serial port (e.g. COM3 or /dev/ttyACM0).")
    parser.add_argument("--baud", type=int, default=9600, help="Baud rate (must match Serial.begin).")
    args = parser.parse_args()

    count = 0
    hits = []
    try:
        for raw in iter_lines(args):
            parsed = parse_radar_line(raw)
            if not parsed:
                continue
            angle, dist = parsed
            count += 1
            if dist == 0:
                print(f"{angle:3d} deg -> no echo (0)")
            else:
                print(f"{angle:3d} deg -> {dist:3d} cm")
                if dist < 50:
                    hits.append((angle, dist))
    except KeyboardInterrupt:
        pass

    print(f"Parsed {count} readings ({len(hits)} close hits < 50 cm).")
    if args.file and count == 0:
        sys.exit(1)


if __name__ == "__main__":
    main()

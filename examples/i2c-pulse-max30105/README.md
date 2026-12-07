---
example: i2c-pulse-max30105
author: Steven Slaa
---

# MAX30105 Pulse Sensor Example

In this example the microcontroller turns a MAX30105 into a heart rate monitor. Put a fingertip
on the sensor and it prints your pulse as a waveform, 25 times a second, along with your heart
rate in beats per minute.

The MAX30105 shines infrared light into your finger and measures how much comes back. Every
heartbeat pushes a little more blood into the fingertip, and blood absorbs infrared, so the
reading dips slightly with each beat. The script removes the large steady part of the reading,
keeps the small ripple that is your pulse, and counts how often it rises. The
[driver README](../../drivers/max30105) explains the sensor.

## Requires
This example needs the [MAX30105 particle and pulse sensor](../../drivers/max30105) driver
installed on the board.
> Install it from the library panel in the Pulsar IoT IDE, or copy the driver's `.py`
> files into `/lib` on the microcontroller yourself.

## Connections

The sensor sits at I2C address `0x57`. The breakout accepts 5V, but wire VIN to 3V3 so its
pull-up resistors keep the I2C lines at 3.3V.

| MAX30105 | ESP32 | Pico |
| --- | --- | --- |
| VIN | 3V3 | 3V3 |
| GND | GND | GND |
| SCL | 22 | 1 |
| SDA | 21 | 0 |
| INT | not connected | not connected |

## Output
```
Place a finger on the sensor
Pulse: -12  BPM: 0
Pulse: 48  BPM: 0
Pulse: 131  BPM: 0
Pulse: 86  BPM: 71
Pulse: -40  BPM: 71
Pulse: -118  BPM: 71
Place a finger on the sensor
```

The BPM starts at 0 and settles after the first few beats. It is the average of the last four.

## Tuning it

- Rest your finger lightly and keep it still. Pressing hard squeezes the blood out and flattens
  the pulse, and every movement shows up as a fake beat.
- If the pulse is a flat line with noise on it, raise `led_current` at the top of the script.
  If the BPM jumps around or IR saturates at 262143, lower it.
- If "Place a finger on the sensor" keeps appearing with your finger on it, lower
  `finger_threshold`. Print `ir` to see what your finger reads.
- This is a hobby heart rate monitor, not a medical one. Expect it to be a few BPM off a chest
  strap, and further off when you move.

## Plotter

Open the **Plotter** tab beside the REPL to see your heartbeat. The pulse line shows the classic
shape: a sharp rise with every beat and a slower fall, sometimes with a small second bump from
the valve closing. The BPM line sits above it as a nearly flat step. Hold your breath for a
while, or breathe deeply, and watch your heart rate drift.

## Tested
- Pyboard v1.1, MicroPython v1.29.0, SoftI2C with SCL on Y9 and SDA on Y10. With a finger
  resting still, the BPM settled within about 6 seconds and stayed between 68 and 73, matching
  the 71 BPM rhythm in the raw signal. A pulse counted by hand at the wrist at the same time
  came out a little lower, at about 64.

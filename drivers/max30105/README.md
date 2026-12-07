---
driver: max30105
author: Steven Slaa
---

# MAX30105 particle and pulse sensor

## What it is

The MAX30105 is an optical sensor made by Maxim, now part of Analog Devices. It has three LEDs
(red, infrared and green) next to a photodetector. It flashes the LEDs and measures how much
light bounces back. Maxim sold it as a smoke detector, because particles in the air scatter the
light back into the detector. Most hobbyists use it as a pulse sensor instead: put a fingertip on
it and the reflected light rises and falls a little with every heartbeat.

The chip runs on 1.8V, so it is almost always sold on a breakout board such as SparkFun's, which
adds the regulators and the I2C pull-ups.

| | |
| --- | --- |
| Measures | reflected red (660nm), infrared (880nm) and green (537nm) light, die temperature |
| Resolution | 18 bit ADC, 15 to 18 bits in use depending on the pulse width |
| Sample rate | 50 to 3200 samples per second, with a 32 sample FIFO |
| LED current | 0 to 50mA per LED |
| Supply | chip 1.8V plus 3.3V to 5V for the LEDs; breakout 3.3V to 5V |
| Interface | I2C, address `0x57`, up to 400kHz |

The MAX30102 is the same chip without the green LED. It reports the same part ID, so this driver
works for it too with `leds=1` or `leds=2`.

## Install

Install it from the Pulsar IoT library panel, or copy `max30105.py` to `/lib` on the board.

## Usage

```python
from machine import Pin, SoftI2C
from max30105 import MAX30105

sensor = MAX30105(SoftI2C(scl=Pin(22), sda=Pin(21), freq=400000))

for red, ir, green in sensor.read():   # every sample since the last call, oldest first
    print("Red:", red, " IR:", ir, " Green:", green)

print(sensor.temperature)             # die temperature in C
```

`read()` returns raw counts from 0 to 262143. They rise as more light comes back. A finger on the
sensor gives a large steady value with a small ripple on top, and that ripple is the pulse. An
empty list just means no new sample has arrived yet.

## Settings

```python
sensor = MAX30105(i2c, leds=2, sample_rate=400, pulse_width=118, average=1, led_current=10)
```

| Argument | Values | Default | Effect |
| --- | --- | --- | --- |
| `leds` | 1, 2, 3 | 3 | red; red and IR; red, IR and green |
| `sample_rate` | 50, 100, 200, 400, 800, 1000, 1600, 3200 | 100 | samples per second, before averaging |
| `pulse_width` | 69, 118, 215, 411 | 411 | LED pulse in us: 15, 16, 17 or 18 bit resolution |
| `adc_range` | 2048, 4096, 8192, 16384 | 4096 | full scale in nA; raise it if readings stick at 262143 |
| `average` | 1, 2, 4, 8, 16, 32 | 4 | samples folded into one FIFO entry |
| `led_current` | 0 to 51 mA | 6.4 | brightness of every LED in use |

## Notes

- Long pulses and several LEDs take time, so the chip silently caps the sample rate. At 411us
  with two LEDs the real limit is 400 samples per second. The datasheet has the full table.
- The FIFO holds 32 entries. At 100 samples per second with 4x averaging that is 1.3 seconds, so
  call `read()` at least that often. If you fall behind, new samples are dropped until you do.
- A finger needs a few mA. Too much current saturates the reading at 262143; too little leaves
  the pulse lost in the noise. `led_current` is the knob to tune for your skin and your mount.
- The readings are raw light, not beats per minute or SpO2. Heart rate needs peak detection on
  the IR signal, and SpO2 needs a calibration curve that this driver does not guess at.
- Ambient light leaks in. Press the finger on gently and shade the sensor for steady readings.
- The die temperature is the chip's own temperature, not your finger's or the room's.
- Interrupts, proximity mode and shutdown are not used.

## Tests

`python3 -B drivers/max30105/test_max30105.py` checks the configuration bits, the FIFO pointer
maths and sample unpacking, and the temperature conversion, off-board.

Written from the [Maxim MAX30105 datasheet](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX30105.pdf).

Used by: [i2c-pulse-max30105](../../examples/i2c-pulse-max30105)

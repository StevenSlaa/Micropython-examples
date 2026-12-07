# Driver for the Maxim MAX30105 particle sensor: red, infrared and green LEDs and a photodetector.
# Datasheet: https://www.analog.com/media/en/technical-documentation/data-sheets/MAX30105.pdf
#
# The chip measures on its own clock and queues samples in a 32 deep FIFO. Each sample is one
# 18 bit reading, three bytes big endian, per LED in use. Reading FIFO_DATA does not move the
# register address, so one burst read empties the queue.

import time

from micropython import const

MAX30105_ADDRESS = const(0x57)

_INT_STATUS2 = const(0x01)
_INT_ENABLE2 = const(0x03)
_FIFO_WR_PTR = const(0x04)  # followed by OVF_COUNTER and FIFO_RD_PTR
_FIFO_DATA = const(0x07)
_FIFO_CONFIG = const(0x08)
_MODE_CONFIG = const(0x09)
_PARTICLE_CONFIG = const(0x0A)
_LED_AMPLITUDE = const(0x0C)  # red, then IR at 0x0D, green at 0x0E
_MULTI_LED_CTRL1 = const(0x11)
_MULTI_LED_CTRL2 = const(0x12)
_TEMP_INT = const(0x1F)  # followed by TEMP_FRAC
_TEMP_CONFIG = const(0x21)
_PART_ID = const(0xFF)

_MODES = {1: 0x02, 2: 0x03, 3: 0x07}  # red only, red and IR, multi-LED
_SAMPLE_RATES = (50, 100, 200, 400, 800, 1000, 1600, 3200)
_PULSE_WIDTHS = (69, 118, 215, 411)  # microseconds: 15, 16, 17 and 18 bit resolution
_ADC_RANGES = (2048, 4096, 8192, 16384)  # full scale in nA
_AVERAGES = (1, 2, 4, 8, 16, 32)


class MAX30105:
    """A MAX30105 on `i2c`, reading reflected light from its red, IR and green LEDs.

    `leds` is how many LEDs to drive: 1 is red, 2 adds IR, 3 adds green. `sample_rate` is in
    samples per second, before `average` folds that many into one FIFO entry. A long
    `pulse_width` (microseconds) gives more resolution but caps the sample rate. `adc_range` is
    the full scale in nA: raise it when readings sit at 262143. `led_current` in mA, 0 to 51, is
    the brightness knob: a finger needs a few mA, smoke detection at a distance much more.
    """

    # ponytail: one current for every LED, no interrupts, no proximity mode, no shutdown. Add them
    # when a project needs per-LED tuning or battery life.
    def __init__(
        self,
        i2c,
        address=MAX30105_ADDRESS,
        leds=3,
        sample_rate=100,
        pulse_width=411,
        adc_range=4096,
        average=4,
        led_current=6.4,
    ):
        for name, value, allowed in (
            ("leds", leds, tuple(_MODES)),
            ("sample_rate", sample_rate, _SAMPLE_RATES),
            ("pulse_width", pulse_width, _PULSE_WIDTHS),
            ("adc_range", adc_range, _ADC_RANGES),
            ("average", average, _AVERAGES),
        ):
            if value not in allowed:
                raise ValueError("%s must be one of %r" % (name, allowed))
        if not 0 <= led_current <= 51:
            raise ValueError("led_current must be between 0 and 51 mA")
        self.i2c = i2c
        self.address = address
        self.leds = leds
        # The first transfer on a freshly made bus can fail while the lines settle (seen on a
        # Pyboard with SoftI2C, on old and new firmware), so ask twice before giving up.
        part = None
        for _ in range(2):
            try:
                part = self._read(_PART_ID)
                break
            except OSError:
                pass
        if part != 0x15:
            raise OSError("No MAX30105 at 0x%02x" % address)

        self._write(_MODE_CONFIG, 0x40)  # reset; the bit clears itself when done
        self._wait(_MODE_CONFIG, 0x40, 0, "reset")
        # Averaging, and no rollover: a full FIFO drops new samples. With rollover it overwrites
        # old ones but the read pointer stays put, so the next reads return stale samples again.
        self._write(_FIFO_CONFIG, _AVERAGES.index(average) << 5)
        self._write(_MODE_CONFIG, _MODES[leds])
        self._write(
            _PARTICLE_CONFIG,
            (_ADC_RANGES.index(adc_range) << 5)
            | (_SAMPLE_RATES.index(sample_rate) << 2)
            | _PULSE_WIDTHS.index(pulse_width),
        )
        amplitude = round(led_current / 0.2)  # 0.2 mA per step
        for led in range(3):
            self._write(_LED_AMPLITUDE + led, amplitude if led < leds else 0)
        if leds == 3:
            # Multi-LED mode reads the LEDs in slots: red, IR, green, fourth slot off.
            self._write(_MULTI_LED_CTRL1, 0x21)
            self._write(_MULTI_LED_CTRL2, 0x03)
        # The temperature ready flag. Its interrupt pin is open drain, harmless left unconnected.
        self._write(_INT_ENABLE2, 0x02)
        # The reset emptied the FIFO. Do not zero its pointers by hand as the datasheet suggests:
        # on a running chip that leaves the overflow counter counting every sample.

    def _read(self, register):
        return self.i2c.readfrom_mem(self.address, register, 1)[0]

    def _write(self, register, value):
        self.i2c.writeto_mem(self.address, register, bytes((value,)))

    def _wait(self, register, mask, value, what):
        for _ in range(100):
            if self._read(register) & mask == value:
                return
            time.sleep_ms(1)
        raise OSError("MAX30105 %s timed out" % what)

    def read(self):
        """Every sample waiting in the FIFO, oldest first, as tuples of raw counts.

        Each tuple is (red,), (red, ir) or (red, ir, green), following `leds`. Counts run from 0
        to 262143 and rise with the light coming back. An empty list means no new sample yet.
        """
        write, overflow, read = self.i2c.readfrom_mem(self.address, _FIFO_WR_PTR, 3)
        # Once samples are dropped the FIFO is full, and the read pointer stops following, so
        # the pointer difference is only right while nothing overflowed.
        count = 32 if overflow else (write - read) & 0x1F
        if not count:
            return []
        data = self.i2c.readfrom_mem(self.address, _FIFO_DATA, count * 3 * self.leds)
        values = [
            int.from_bytes(data[i : i + 3], "big") & 0x3FFFF for i in range(0, len(data), 3)
        ]
        return [tuple(values[i : i + self.leds]) for i in range(0, len(values), self.leds)]

    @property
    def temperature(self):
        """The die temperature in C, in 0.0625 C steps. Takes about 30ms."""
        self._write(_TEMP_CONFIG, 0x01)
        # TEMP_EN clears as the conversion starts, not when it ends, so wait for the ready flag.
        self._wait(_INT_STATUS2, 0x02, 0x02, "temperature")
        whole, fraction = self.i2c.readfrom_mem(self.address, _TEMP_INT, 2)
        if whole > 127:
            whole -= 256
        return whole + (fraction & 0x0F) * 0.0625

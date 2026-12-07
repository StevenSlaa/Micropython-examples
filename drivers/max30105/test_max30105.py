# Run with: python3 -B drivers/max30105/test_max30105.py
# A fake bus of 8 bit registers with a FIFO behind FIFO_DATA, to check the configuration bits,
# the sample unpacking and the temperature maths off-board.
import sys, time, types

sys.modules["micropython"] = types.SimpleNamespace(const=lambda value: value)
time.sleep_ms = lambda ms: None
from max30105 import MAX30105  # noqa: E402


class _I2C:
    def __init__(self, part=0x15, first_fails=False):
        self.registers = {0xFF: part}
        self.fifo = b""
        self.temperature = (0, 0)
        self.first_fails = first_fails

    def readfrom_mem(self, address, register, length):
        if address != 0x57 or self.first_fails:
            self.first_fails = False
            raise OSError(19)  # ENODEV, what MicroPython raises on a NACK
        if register == 0x07:
            assert length == len(self.fifo), "read exactly the samples that are waiting"
            data, self.fifo = self.fifo, b""
            return data
        data = bytes(self.registers.get(register + i, 0) for i in range(length))
        if register == 0x01:
            self.registers[0x01] = 0  # status flags clear when read
        return data

    def writeto_mem(self, address, register, data):
        assert address == 0x57
        for i, value in enumerate(data):
            self.registers[register + i] = value
        if register == 0x09:
            self.registers[0x09] &= ~0x40  # reset finishes at once
        if register == 0x21:
            self.registers[0x21] = 0  # TEMP_EN clears as the conversion starts
            self.registers[0x01] = 0x02  # and here it finishes at once: the ready flag
            self.registers[0x1F], self.registers[0x20] = self.temperature

    def queue(self, samples):
        self.fifo = b"".join(v.to_bytes(3, "big") for sample in samples for v in sample)
        self.registers[0x04] = len(samples) & 0x1F  # write pointer ahead of read pointer 0


# Nothing at the address, or another chip there, gives a message that names the part.
try:
    MAX30105(_I2C(part=0x11))
    raise AssertionError("a foreign device must be rejected")
except OSError as error:
    assert "MAX30105" in str(error), error
try:
    MAX30105(_I2C(), address=0x58)
    raise AssertionError("an empty address must be reported")
except OSError as error:
    assert "MAX30105" in str(error), error

# A first transfer that fails while the bus settles is retried once.
MAX30105(_I2C(first_fails=True))

# Defaults: 4x averaging without rollover, multi-LED, 4096 nA, 100 sps, 411us, 6.4 mA on all three.
bus = _I2C()
sensor = MAX30105(bus)
r = bus.registers
assert r[0x08] == 0x40, hex(r[0x08])
assert r[0x09] == 0x07, hex(r[0x09])
assert r[0x0A] == 0x27, hex(r[0x0A])
assert (r[0x0C], r[0x0D], r[0x0E]) == (32, 32, 32)
assert (r[0x11], r[0x12]) == (0x21, 0x03)
assert r[0x03] == 0x02, "temperature ready flag enabled"
assert not {0x04, 0x05, 0x06} & set(r), "zeroing the FIFO pointers breaks the overflow count"

# Samples come back oldest first, one tuple per sample, with bits above 18 masked off.
bus.queue([(1000, 2000, 3000), (262143, 0, 0xFFFFFF)])
assert sensor.read() == [(1000, 2000, 3000), (262143, 0, 0x3FFFF)]
bus.registers[0x04] = 0
assert sensor.read() == []

# Two LEDs: red and IR mode, green off, two values per sample.
two = MAX30105(_I2C(), leds=2, sample_rate=400, pulse_width=118, adc_range=16384, average=1)
r = two.i2c.registers
assert r[0x09] == 0x03 and r[0x0E] == 0
assert r[0x0A] == (3 << 5) | (3 << 2) | 1, hex(r[0x0A])
assert r[0x08] == 0x00, hex(r[0x08])
two.i2c.queue([(5, 6), (7, 8), (9, 10)])
assert two.read() == [(5, 6), (7, 8), (9, 10)]

# The write pointer wraps at 32.
two.i2c.registers[0x06] = 30
two.i2c.queue([(1, 2)] * 3)
two.i2c.registers[0x04] = 1
assert len(two.read()) == 3

# An overflow means the FIFO is full, even though the pointers are equal.
two.i2c.queue([(1, 2)] * 32)
two.i2c.registers[0x04] = two.i2c.registers[0x06] = 5
two.i2c.registers[0x05] = 3
assert len(two.read()) == 32

# Temperature: signed whole degrees plus sixteenths.
bus.temperature = (25, 4)
assert sensor.temperature == 25.25
bus.temperature = (0xFF, 8)  # -1 + 0.5
assert sensor.temperature == -0.5

for bad in ({"leds": 4}, {"sample_rate": 60}, {"pulse_width": 100}, {"led_current": 52}):
    try:
        MAX30105(_I2C(), **bad)
        raise AssertionError("an unknown setting must be refused: %r" % bad)
    except ValueError:
        pass

print("max30105: ok")

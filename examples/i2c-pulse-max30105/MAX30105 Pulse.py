from machine import Pin, SoftI2C
from time import sleep_ms
from max30105 import MAX30105

# Configuration
# pins
sda_pin = 21
scl_pin = 22
# LED brightness in mA. Raise it if the pulse is weak, lower it if IR reads 262143
led_current = 6.4
# an IR reading below this means there is no finger on the sensor
finger_threshold = 50000
# 200 samples per second, averaged 8 at a time, gives 25 readings per second
sample_rate = 200
average = 8
rate = sample_rate / average

i2c = SoftI2C(sda=Pin(sda_pin), scl=Pin(scl_pin), freq=400000)
sensor = MAX30105(
    i2c, leds=2, sample_rate=sample_rate, average=average, led_current=led_current
)

baseline = None  # the slow, steady part of the IR reading; None while there is no finger
pulse = 0  # what is left after removing it: the heartbeat
since_beat = 0  # readings since the last beat
intervals = []  # the last few beat intervals, in readings
bpm = 0

print("Place a finger on the sensor")
while True:
    for red, ir in sensor.read():
        if ir < finger_threshold:
            if baseline is not None:
                print("Place a finger on the sensor")
                baseline = None
            continue
        if baseline is None:
            baseline, pulse, since_beat, intervals, bpm = ir, 0, 0, [], 0

        # Follow the steady level, about a second behind, and keep what changes faster. Slower
        # lags behind a finger shifting its pressure; faster eats the pulse itself.
        # Blood absorbs infrared, so each beat dips the reading: subtract the other way round
        # so beats point up. The second filter smooths away the sample noise.
        baseline += (ir - baseline) * 0.05
        previous = pulse
        pulse += ((baseline - ir) - pulse) * 0.3

        # A beat is the pulse crossing zero on the way up. Ignore crossings closer than 0.3s
        # (above 200 BPM, so noise) and forget gaps over 2s (below 30 BPM, so a lost signal).
        since_beat += 1
        if previous < 0 <= pulse and since_beat >= rate * 0.3:
            if since_beat <= rate * 2:
                intervals = (intervals + [since_beat])[-4:]
                bpm = 60 * rate * len(intervals) / sum(intervals)
            since_beat = 0

        print("Pulse: %d  BPM: %d" % (pulse, bpm))
    sleep_ms(20)

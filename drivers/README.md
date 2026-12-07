# Drivers

Hardware drivers installed to `/lib` on the board. Each directory is one driver; the directory
name is the id examples put in their `requires` list.

<!-- generated:start -->
| Driver | Modules | Used by |
| --- | --- | --- |
| [ahrs](ahrs) | `ahrs.py` | — |
| [aioble](aioble) | `aioble/__init__.py`, `aioble/central.py`, `aioble/client.py`, `aioble/core.py`, `aioble/device.py`, `aioble/l2cap.py`, `aioble/peripheral.py`, `aioble/security.py`, `aioble/server.py` | [ble-scan](../examples/ble-scan), [ble-peripheral](../examples/ble-peripheral), [ble-central](../examples/ble-central), [ble-iphone-notifications](../examples/ble-iphone-notifications), [ble-uart](../examples/ble-uart), [ble-hid-media-remote](../examples/ble-hid-media-remote) |
| [axs15231b](axs15231b) | `axs15231b.py` | [t-display-s3-long](../examples/t-display-s3-long) |
| [bh1750](bh1750) | `bh1750.py` | [i2c-light-bh1750](../examples/i2c-light-bh1750) |
| [bmm150](bmm150) | `bmm150.py` | [i2c-compass-bmm150](../examples/i2c-compass-bmm150) |
| [bmp280](bmp280) | `bmp280.py` | [i2c-bmp280](../examples/i2c-bmp280) |
| [dht](dht) | `dht_sensor.py` | [dht-sensor](../examples/dht-sensor) |
| [ds3231](ds3231) | `ds3231.py` | [i2c-rtc-ds3231](../examples/i2c-rtc-ds3231) |
| [eeprom](eeprom) | `eeprom.py` | [i2c-eeprom](../examples/i2c-eeprom) |
| [hcsr04](hcsr04) | `hcsr04.py` | [ultrasonic-distance-sensor-hc-sr04](../examples/ultrasonic-distance-sensor-hc-sr04) |
| [hmc5883l](hmc5883l) | `hmc5883l.py` | [i2c-compass-hmc5883l](../examples/i2c-compass-hmc5883l) |
| [hx711](hx711) | `hx711.py` | [hx711-scale](../examples/hx711-scale) |
| [i2c-lcd](i2c-lcd) | `i2c_lcd.py`, `lcd_api.py` | [i2c-liquid-crystal-display](../examples/i2c-liquid-crystal-display) |
| [ir-receiver](ir-receiver) | `ir_receiver.py` | [ir-remote-nec](../examples/ir-remote-nec) |
| [ir-transmitter](ir-transmitter) | `ir_transmitter.py` | [ir-remote-send](../examples/ir-remote-send) |
| [keypad](keypad) | `keypad.py` | [keypad-4x4](../examples/keypad-4x4) |
| [lorawan](lorawan) | `lorawan.py` | [lorawan-ttn](../examples/lorawan-ttn) |
| [max30105](max30105) | `max30105.py` | [i2c-pulse-max30105](../examples/i2c-pulse-max30105) |
| [max7219](max7219) | `max7219.py` | [spi-led-matrix-max7219](../examples/spi-led-matrix-max7219) |
| [meshtastic](meshtastic) | `meshtastic.py` | [ttgo-lora32-meshtastic-chat](../examples/ttgo-lora32-meshtastic-chat) |
| [mfrc522](mfrc522) | `mfrc522.py` | [spi-rfid-rc522](../examples/spi-rfid-rc522) |
| [motor](motor) | `motor.py` | [dc-motor-l293d](../examples/dc-motor-l293d) |
| [mpu6050](mpu6050) | `mpu6050.py` | [i2c-mpu-6050](../examples/i2c-mpu-6050) |
| [mux74hc4051](mux74hc4051) | `mux74hc4051.py` | [mux-74hc4051](../examples/mux-74hc4051) |
| [nrf24l01](nrf24l01) | `nrf24l01.py` | [nrf24-send](../examples/nrf24-send), [nrf24-receive](../examples/nrf24-receive) |
| [ov3660](ov3660) | `ov3660.py` | [camera-ov3660](../examples/camera-ov3660) |
| [p9813](p9813) | `p9813.py` | [p9813-rgb-led](../examples/p9813-rgb-led) |
| [piezo](piezo) | `piezo.py` | [piezo-buzzer](../examples/piezo-buzzer) |
| [pixels](pixels) | `pixels.py` | — |
| [qmc5883l](qmc5883l) | `qmc5883l.py` | [i2c-compass-qmc5883l](../examples/i2c-compass-qmc5883l) |
| [rgb565-display](rgb565-display) | `rgb565_display.py` | [t-display-s3-long](../examples/t-display-s3-long), [ttgo-t-display-s3](../examples/ttgo-t-display-s3), [ttgo-t-display-s3-espnow-receive](../examples/ttgo-t-display-s3-espnow-receive) |
| [rotary](rotary) | `rotary.py` | [rotary-encoder](../examples/rotary-encoder) |
| [rs485](rs485) | `rs485.py` | [rs485-link](../examples/rs485-link) |
| [servo](servo) | `servo.py` | [servo](../examples/servo) |
| [sh1106](sh1106) | `sh1106.py` | [oled-042-esp32c3](../examples/oled-042-esp32c3), [oled-13-sh1106](../examples/oled-13-sh1106) |
| [sr74hc595](sr74hc595) | `sr74hc595.py` | [seven-segment-74hc595](../examples/seven-segment-74hc595) |
| [ssd1306](ssd1306) | `ssd1306.py` | [ttgo-lora32-link](../examples/ttgo-lora32-link), [ttgo-lora32-meshtastic-chat](../examples/ttgo-lora32-meshtastic-chat) |
| [ssd1680](ssd1680) | `ssd1680.py` | [spi-epaper-ssd1680](../examples/spi-epaper-ssd1680) |
| [st7789-parallel](st7789-parallel) | `st7789_parallel.py` | [ttgo-t-display-s3](../examples/ttgo-t-display-s3), [ttgo-t-display-s3-espnow-receive](../examples/ttgo-t-display-s3-espnow-receive) |
| [st7789py](st7789py) | `st7789py.py`, `vga2_16x32.py` | [spi-st7789-display](../examples/spi-st7789-display), [ttgo-t-display](../examples/ttgo-t-display), [xiao-rp2040-st7789](../examples/xiao-rp2040-st7789), [ttgo-t-display-espnow-send](../examples/ttgo-t-display-espnow-send) |
| [stepper](stepper) | `stepper.py` | [stepper](../examples/stepper) |
| [sx127x](sx127x) | `sx127x.py` | [lora-send](../examples/lora-send), [lora-receive](../examples/lora-receive), [ttgo-lora32-link](../examples/ttgo-lora32-link), [ttgo-lora32-meshtastic-chat](../examples/ttgo-lora32-meshtastic-chat), [lorawan-ttn](../examples/lorawan-ttn) |
| [sy6970](sy6970) | `sy6970.py` | [t-display-s3-long](../examples/t-display-s3-long) |
| [tc74](tc74) | `tc74.py` | — |
| [tm1637](tm1637) | `tm1637.py` | [tm1637-7-segment-display](../examples/tm1637-7-segment-display) |
| [umqtt](umqtt) | `umqtt/simple.py` | [mqtt](../examples/mqtt) |
| [vcnl4040](vcnl4040) | `vcnl4040.py` | [i2c-proximity-vcnl4040](../examples/i2c-proximity-vcnl4040) |
| [veml7700](veml7700) | `veml7700.py` | [i2c-light-veml7700](../examples/i2c-light-veml7700) |
| [vl6180x](vl6180x) | `vl6180x.py` | [i2c-tof-vl6180x](../examples/i2c-tof-vl6180x) |
| [wifi](wifi) | `wifi.py` | [t-display-s3-long](../examples/t-display-s3-long), [ttgo-lora32-meshtastic-chat](../examples/ttgo-lora32-meshtastic-chat), [wifi-access-point](../examples/wifi-access-point), [wifi-dns](../examples/wifi-dns), [mqtt](../examples/mqtt), [wifi-captive-portal](../examples/wifi-captive-portal) |
<!-- generated:end -->

Adding one is a directory with `driver.json`, `README.md`, and the modules — see
[CONTRIBUTING.md](../CONTRIBUTING.md). The table above is written by
`scripts/generate-manifest.py`.

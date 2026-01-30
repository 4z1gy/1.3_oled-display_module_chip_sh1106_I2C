from luma.core.interface.serial import spi, i2c
from luma.core.render import canvas
from luma.oled.device import sh1106, sh1107, ssd1306 # בחר את הדרייבר המתאים למודול שלך
import time

# הגדרות עבור ממשק SPI (הנפוץ עבור מודולי 1.3 אינץ')
# יש לוודא שהפינים מתאימים לחיווט שלך (למשל, DC=24, RST=25, CS=8)
try:
    serial = spi(port=0, device=0, cs_high=False, bus_speed_hz=8000000, transfer_size=4096, gpio_DC=24, gpio_RST=25)
    # התאם את מחלקת ההתקן לדרייבר הספציפי של המודול (SH1106 או SH1107)
    device = sh1106(serial, rotate=0) # או sh1107(serial)
except:
    # אם SPI לא עובד או אם אתה משתמש ב-I2C, נסה את זה:
    serial = i2c(port=1, address=0x3C) # כתובת I2C הנפוצה היא 0x3C או 0x3D
    device = sh1106(serial, rotate=0) # או sh1107(serial)

# צייר על הקנבס
with canvas(device) as draw:
    draw.text((0, 0), "Hello, RPi 5!", fill="blue")
    draw.text((0, 10), "1.3 OLED Display", fill="blue")
    draw.text((0, 20), "Python Program", fill="blue")
    draw.text((0, 30), time.strftime("%H:%M:%S"), fill="blue")

time.sleep(10)
with canvas(device) as draw:
    draw.text((0, 30), time.strftime("%H:%M:%S"), fill="blue")
time.sleep(10)
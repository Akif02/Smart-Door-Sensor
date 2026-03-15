import network
import time
import urequests
from machine import Pin

# WLAN
SSID = "Wlan-name"
PASSWORD = "Wlan-Passwort"

# Telegram
BOT_TOKEN = "Dein_Bot_Token"
CHAT_ID = "......"

sensor = Pin(15, Pin.IN, Pin.PULL_UP)

# WLAN verbinden
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(SSID, PASSWORD)

print("Verbinde WLAN...")

while not wlan.isconnected():
    time.sleep(1)

print("WLAN verbunden")
print(wlan.ifconfig())

# Telegram Funktion
def send(msg):
    url = "https://api.telegram.org/bot" + BOT_TOKEN + "/sendMessage"
    url += "?chat_id=" + CHAT_ID + "&text=" + msg
    r = urequests.get(url)
    r.close()

send("Pico gestartet. Tueralarm aktiv.")
last = sensor.value()

while True:

    now = sensor.value()

    if last == 1 and now == 0:
        print("Tuer geöffnet")
        send("🚪 Tuer wurde geöffnet")

    last = now
    time.sleep(0.1)
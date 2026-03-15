# Raspberry Pi Pico W – Smart Door Sensor (Telegram Alarm)

Dieses Projekt nutzt einen Raspberry Pi Pico W und ein **LM393-3 Sensor-Modul**, um zu erkennen, wenn eine Tür geöffnet wird. Sobald der Sensor auslöst, sendet der Pico eine Telegram-Benachrichtigung direkt an dein Smartphone. 

Das Gerät verbindet sich mit dem WLAN und kommuniziert mit der Telegram Bot API, um Alarme in Echtzeit zu versenden.

## 🎥 Projekt-Demo

https://github.com/user-attachments/assets/9f1965c3-6a36-424c-a7b4-f2aa0736b1f4

---

## 🌟 Features
* Erkennung einer geöffneten Tür über ein LM393-Modul
* Versenden einer sofortigen Telegram-Nachricht
* Automatischer Start beim Einschalten (Boot)
* Basiert auf MicroPython
* Kompatibel mit dem Raspberry Pi Pico W

## 🛠 Hardware-Anforderungen
* Raspberry Pi Pico W
* LM393-3 Sensor-Modul (3 Pins: VCC, GND, DO)
* Jumper-Kabel (Steckbrücken)
* USB-Kabel zur Stromversorgung/Programmierung
* WLAN-Verbindung
* Smartphone mit installierter Telegram-App

## 🔌 Verkabelung
Schließe das LM393-3 Sensor-Modul wie folgt an den Pico an:

| Sensor Pin | Pico Pin | 
| :--- | :--- |
| **VCC** | **3V3 (Pin 36)** |
| **GND** | **GND** |
| **DO / OUT** | **GP15** |


## 💻 Software-Anforderungen
* MicroPython-Firmware für den Pico W
* [Thonny IDE](https://thonny.org/)
* Ein Telegram-Account

---

## 🚀 Einrichtung

### 1. MicroPython installieren
Lade MicroPython für den Pico W herunter und installiere es:
👉 [https://micropython.org/download/rp2-pico-w/](https://micropython.org/download/rp2-pico-w/)

Wähle anschließend in Thonny:
`Ausführen` → `Interpreter konfigurieren` → **MicroPython (Raspberry Pi Pico)**

### 2. Telegram Bot erstellen
Öffne Telegram und suche nach dem Bot: **@BotFather**
Sende ihm nacheinander folgende Befehle:
* `/start`
* `/newbot`

Folge den Anweisungen. Der BotFather gibt dir am Ende einen **BOT TOKEN**.
*Beispiel:* `123456789:ABCDEF123456...`

### 3. Chat-ID herausfinden
Öffne den folgenden Link in deinem Browser (ersetze `YOUR_BOT_TOKEN` mit deinem echten Token):
`https://api.telegram.org/botYOUR_BOT_TOKEN/getUpdates`

> ⚠️ **Wichtig:** Du musst *zuerst* eine Nachricht an deinen neuen Bot in Telegram senden, bevor du die Seite aktualisierst!

In der JSON-Antwort auf der Webseite findest du nun deine `chat_id`.
*Beispiel:* `"chat":{"id":604865539}`

### 4. Code konfigurieren
Trage deine WLAN- und Telegram-Daten in den Code ein:

```python
SSID = "DEIN_WLAN_NAME"
PASSWORD = "DEIN_WLAN_PASSWORT"

BOT_TOKEN = "DEIN_BOT_TOKEN"
CHAT_ID = "DEINE_CHAT_ID"

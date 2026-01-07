from picozero import pico_led
import network
import urequests
import machine
import time
import os

SSID = os.getenv("SSID")
PASSWORD = os.getenv("PASSWORD")
WEBHOOK_URL = os.getenv("WEBHOOK_URL")
MESSAGE = os.getenv("MESSAGE")

BUTTON_PIN = os.getenv("BUTTON_PIN")
LED_PIN = os.getenv("LED_PIN")
COOLDOWN = 1
BUTTON_COOLDOWN = 0.25
WIFI_COOLDOWN = 0.25
TICK_SPEED = 0.05

button = machine.Pin(BUTTON_PIN, machine.Pin.IN, machine.Pin.PULL_UP)
led = machine.Pin(LED_PIN, machine.Pin.OUT)

# Helper function to blink the LED
def blink_led(times=4, delay=0.15):
    for _ in range(times):
        led.on()
        time.sleep(delay)
        led.off()
        time.sleep(delay)

# Helper function to connect to WiFi
def connect_wifi():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.connect(SSID, PASSWORD)
    
    print("Connecting to WiFi...")
    while not wlan.isconnected():
        time.sleep(WIFI_COOLDOWN)
    
    print("Connected:", wlan.ifconfig())
    blink_led(2, 0.25)

# Helper function to send a Discord message
def send_discord_message():
    payload = {
        "content": MESSAGE
    }
    r = urequests.post(WEBHOOK_URL, json=payload)
    r.close()

# Init
pico_led.on()
connect_wifi()
last_press = 0

# Main Loop
while True:
    if button.value() == 0: # Button Pressed
        now = time.time()
        if now - last_press > COOLDOWN:
            print("Button Pressed")
            send_discord_message()
            blink_led()
            last_press = now
        time.sleep(BUTTON_COOLDOWN) # Button Cooldown
    time.sleep(TICK_SPEED) # Tick Speed
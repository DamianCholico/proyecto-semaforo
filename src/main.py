from machine import Pin
from time import sleep

rojo = Pin(13, Pin.OUT)
amarillo = Pin(14, Pin.OUT)
verde = Pin(27, Pin.OUT)

while True:
    rojo.value(1)
    amarillo.value(0)
    verde.value(0)
    sleep(5)

    rojo.value(0)
    amarillo.value(0)
    verde.value(1)
    sleep(3.5)

    for _ in range(3):
        verde.value(0)
        sleep(0.25)
        verde.value(1)
        sleep(0.25)

    verde.value(0)
    amarillo.value(1)
    sleep(2)

    for _ in range(4):
        amarillo.value(1)
        sleep(0.25)
        amarillo.value(0)
        sleep(0.25)

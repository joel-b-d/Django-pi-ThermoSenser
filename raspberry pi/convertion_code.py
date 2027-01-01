import RPi.GPIO as GPIO
import time
import requests

URL="https://django-pi-thermosenser.onrender.com/sender/"

# GPIO pins 
SCK_PIN = 9  # Serial clock
CS_PIN = 10  # Chip select
SO_PIN = 11  # Serial data out | there is no MOSI, the chip is read-only

GPIO.setmode(GPIO.BCM)
GPIO.setup(SCK_PIN, GPIO.OUT)
GPIO.setup(CS_PIN, GPIO.OUT)
GPIO.setup(SO_PIN, GPIO.IN)

# at idle chip selector high and clock low
GPIO.output(CS_PIN, GPIO.HIGH)
GPIO.output(SCK_PIN, GPIO.LOW)


def read_celsius():
    # cs to low to indicate start send 16 bit
    GPIO.output(CS_PIN, GPIO.LOW)

    raw_value = 0
    for i in range(16):
        # clock high then one bit from last released
        GPIO.output(SCK_PIN, GPIO.HIGH)
        raw_value <<= 1
        if GPIO.input(SO_PIN):
            raw_value |= 1
        GPIO.output(SCK_PIN, GPIO.LOW)

    # Release the module
    GPIO.output(CS_PIN, GPIO.HIGH)

    # Bit D2 is the fault flag, it is set to 1 when no thermocouple is connected
    if raw_value & 0x4:
        return None

    # Bits D14-D3 contain 12-bit temperature reading | each step is 0.25°C
    return (raw_value >> 3) * 0.25


try:
    while True:
        celsius = read_celsius()

        if celsius is None:
            print("No thermocouple attached, check the probe wiring")
        else:
            fahrenheit = celsius * 9 / 5 + 32
            serializer=requests.post(URL,json={"deg": celsius, "fah": fahrenheit}, timeout=5)
            print(f"Degree: {celsius:.2f}°C  Fahrenheit :{fahrenheit:.2f}°F \n|XXX|  ", 
                   serializer.status_code,serializer.text)

        time.sleep(.22)


except requests.exceptions.RequestException as e:
    print("send failed sir,  ", e)

except KeyboardInterrupt:
    print("\nExiting...")

finally:
    GPIO.cleanup()

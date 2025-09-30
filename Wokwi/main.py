from network import (WLAN, STA_IF)
from time import (time, sleep)
from machine import Pin, ADC
from dht import DHT22
from asyncio import run as run_async
from sys import exit
# from signal import (SIGINT, SIGTERM, signal)

true: int = ~(0 << 1)
false: int = 0

class Device(object):
    def __init__(self) -> None:
        self.devices: dict = {}

        self.is_running: bool = True

        # signal(SIGINT, lambda *args, **kwargs: self.close())
        # signal(SIGTERM, lambda *args, **kwargs: self.close())

    def add_device(self, key: str, dev: object) -> object:
       self.devices[key] = dev

       return (dev)
    
    def get_device(self, key: str) -> object:
        return (self.devices.get(key, None))
    
    def mainloop(self):
       while self.is_running:
          continue
       
    def close(self):
       self.is_running: bool = False

    def __del__(self):
       self.close()

class ESP32(Device):
    def __init__(self) -> None:
       super().__init__()

    async def connect_wlan(self, timeout: int = 1024 * 10) -> int:
        start = time()
        sta_if = WLAN(STA_IF)
        sta_if.active(True)
        sta_if.connect('Wokwi-GUEST', '')
        while not sta_if.isconnected():
            if (time() - start > timeout):
                raise TimeoutError()
            continue

        self.add_device("wlan", sta_if)
        return (true)
    
    def mainloop(self):
       run_async(self.connect_wlan())

       return super().mainloop()

class Ws2ESP32(ESP32):
    def __init__(self):
       super().__init__()

    async def collect_data(self) -> dict:
        sensor = self.get_device("sensor")
        sensor1 = self.get_device("sensor_light")
        sensor.measure()
    
        return {
            "temp": sensor.temperature(),
            "humidity": sensor.humidity(),
            "light": 100 - ((100 - 0) * sensor1.read() / 4095)
        }

    def mainloop(self, interval = 1024.0, collect_same_data: bool = False):
        last_data: dict = {
            "temp": 0.0,
            "humidity": 0.0,
            "light": 0.0
        }
        light_sensor: ADC = ADC(Pin(34))
        light_sensor.atten(ADC.ATTN_11DB)

        run_async(self.connect_wlan())

        self.add_device("sensor", DHT22(Pin(15)))
        self.add_device("sensor_light", light_sensor)
    
        while self.is_running:
            data = run_async(self.collect_data())

            if (collect_same_data or not all(map(lambda x: last_data[x] == data[x], last_data))):
                print(f"{last_data} -> {data}")

                last_data = data
    
            sleep(interval / 1024.0)

def main() -> int:
  esp32: Ws2ESP32 = Ws2ESP32()
  esp32.mainloop(1024, True)
  return (0)

exit(main())

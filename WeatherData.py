

import random

class WeatherDataset:

    def __init__(self, temp, speed, direction,time,pressure,humidity):
        self.temp = temp
        self.speed = speed
        self.direction = direction
        self.time = time
        self.pressure = pressure
        self.humidity = humidity
    
    @property
    def Summarise(self):
        return '{} degrees celcius, {} km/hr, {} Degrees, {} , {}mmHg , {} RN '.format(self.temp, self.speed,self.direction,self.time,self.pressure,self.humidity)

    def collectData(self):
        self.temp = round(random.uniform(-10, 40), 1)
        self.speed = round(random.uniform(0, 100), 1)
        self.direction = round(random.uniform(0, 360), 1)
        self.time = round(random.uniform(0,2400),0)
        self.pressure = round(random.uniform(720, 800), 1)
        self.humidity = round(random.uniform(20, 100), 1)
        
        return self 
    
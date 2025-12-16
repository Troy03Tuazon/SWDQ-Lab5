import unittest

from WeatherData import WeatherDataset

class TestWeatherData(unittest.TestCase):

    #1st test
    def test_CollectWeatherData(self):
        print('Summarise Test')

        Data1 = WeatherDataset(25,40,127,1500,40,40)
        self.assertEqual(Data1.Summarise, '25 degrees celcius, 40 km/hr, 127 Degrees, 1500 , 40mmHg , 40 RN ')
        
    def test_collectData(self):
        print('CollectData Test')
        
        Data1 = WeatherDataset(25,40,127,1500,40,40)
        print(Data1.Summarise)

        Data1.collectData()
        print(Data1.Summarise)

    
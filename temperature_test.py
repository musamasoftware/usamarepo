import unittest
def celsius_to_fahrenheit(celsius):
    if not isinstance(celsius, (int, float)):
        raise TypeError("Input must be a number")
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    if not isinstance(fahrenheit, (int, float)):
        raise TypeError("Input must be a number")
    return (fahrenheit - 32) * 5/9

class TestTemperatureConversion(unittest.TestCase):

    #Normal cases
    def test_celsius_to_fahrenheit_normal(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(0), 32.0)
        self.assertAlmostEqual(celsius_to_fahrenheit(100), 212.0)

    def test_fahrenheit_to_celsius_normal(self):
        self.assertAlmostEqual(fahrenheit_to_celsius(32), 0.0)
        self.assertAlmostEqual(fahrenheit_to_celsius(212), 100.0)

    #Edge cases
    def test_celsius_to_fahrenheit_absolute_zero(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(-273.15), -459.67, places=2)

    def test_fahrenheit_to_celsius_absolute_zero(self):
        self.assertAlmostEqual(fahrenheit_to_celsius(-459.67), -273.15, places=2)

    def test_extreme_temperatures(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(1000), 1832.0)
        self.assertAlmostEqual(fahrenheit_to_celsius(1832), 1000.0)

    #Error cases
    def test_celsius_to_fahrenheit_invalid_type(self):
        with self.assertRaises(TypeError):
            celsius_to_fahrenheit("hot")

    def test_fahrenheit_to_celsius_invalid_type(self):
        with self.assertRaises(TypeError):
            fahrenheit_to_celsius(None)

    def test_celsius_to_fahrenheit_list_input(self):
        with self.assertRaises(TypeError):
            celsius_to_fahrenheit([25])

    def test_fahrenheit_to_celsius_dict_input(self):
        with self.assertRaises(TypeError):
            fahrenheit_to_celsius({"temp": 32})

if __name__ == "__main__":
    unittest.main()
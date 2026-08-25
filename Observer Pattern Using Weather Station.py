class WeatherStation:
    def __init__(self):
        self.temperature = 0
        self.displays = []

    # Register a display device
    def register_display(self, display):
        self.displays.append(display)

    # Remove a display device
    def remove_display(self, display):
        self.displays.remove(display)

    # Notify all registered displays
    def notify_displays(self):
        for display in self.displays:
            display.update(self.temperature)

    # Change temperature
    def set_temperature(self, temperature):
        print(f"\nWeather Station: Temperature changed to {temperature}°C")
        self.temperature = temperature
        self.notify_displays()


class DisplayDevice:
    def update(self, temperature):
        print(f"Display Device: Temperature is {temperature}°C")


class MobileDisplay(DisplayDevice):
    def update(self, temperature):
        print(f"Mobile Display: Temperature is {temperature}°C")


class TVDisplay(DisplayDevice):
    def update(self, temperature):
        print(f"TV Display: Temperature is {temperature}°C")


class SmartWatchDisplay(DisplayDevice):
    def update(self, temperature):
        print(f"Smart Watch: Temperature is {temperature}°C")


# Create Weather Station
weather_station = WeatherStation()

# Create display devices
mobile = MobileDisplay()
tv = TVDisplay()
watch = SmartWatchDisplay()

# Register displays
weather_station.register_display(mobile)
weather_station.register_display(tv)
weather_station.register_display(watch)

# Change temperature
weather_station.set_temperature(25)
weather_station.set_temperature(30)
weather_station.set_temperature(28)
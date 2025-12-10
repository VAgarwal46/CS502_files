def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit"""
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit


def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius"""
    celsius = (fahrenheit - 32) * 5/9 
    return celsius


def find_hottest_day(temperatures):
    """Find the index of the hottest day"""
    max_temp = temperatures[0]
    max_index = 0
    for i in range(len(temperatures)):
        if temperatures[i] > max_temp:
            max_temp = temperatures[i]
            max_index = i 
    return max_index + 1 


def calculate_temperature_change(temps):
    """Calculate day-to-day temperature changes"""
    changes = []
    for i in range(len(temps) - 1):
        change = temps[i+1] - temps[i] 
        changes.append(change)
    return changes


def get_extreme_temps(temperatures):
    """Get the minimum and maximum temperatures"""
    if len(temperatures) == 0:
        return None, None
    
    min_temp = temperatures[0]
    max_temp = temperatures[0]
    
    for temp in temperatures:
        if temp < min_temp:
            min_temp = temp
        if temp > max_temp:
            max_temp = temp
    
    return min_temp, max_temp


def test():
    # Test 1: Temperature conversion
    celsius_temp = 25
    print(f"{celsius_temp}°C = {celsius_to_fahrenheit(celsius_temp):.1f}°F")
    print(f"Expected: 77.0°F\n")
    
    fahrenheit_temp = 77
    print(f"{fahrenheit_temp}°F = {fahrenheit_to_celsius(fahrenheit_temp):.1f}°C")
    print(f"Expected: 25.0°C\n")
    
    # Test 2: Find hottest day
    week_temps = [72, 75, 80, 78, 85, 82, 79]
    hottest = find_hottest_day(week_temps)
    print(f"Week temperatures: {week_temps}")
    print(f"Hottest day: Day {hottest}")
    print(f"Expected: Day 5\n")
    
    # Test 3: Temperature changes
    daily_temps = [70, 72, 68, 71, 73]
    changes = calculate_temperature_change(daily_temps)
    print(f"Daily temps: {daily_temps}")
    print(f"Day-to-day changes: {changes}")
    print(f"Expected: [2, -4, 3, 2]\n")
    
    # Test 4: Extreme temperatures
    temps = [65, 72, 68, 80, 75, 70]
    temps2 = []
    min_t, max_t = get_extreme_temps(temps)
    print(f"Temperatures: {temps}")
    print(f"Min: {min_t}°F, Max: {max_t}°F")
    print(f"Expected: Min: 65°F, Max: 80°F")
    min_t, max_t = get_extreme_temps(temps2)
    print(f"Temperatures: {temps2}")
    print(f"Min: {min_t}°F, Max: {max_t}°F")
    print("This error should be handled")

test()
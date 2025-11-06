
import matplotlib.pyplot as plt

# 1. Plot the daily temperature (°C) for one week
days = ['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
temp = [30,32,31,29,28,27,26]
plt.plot(days, temp)
plt.title("Daily Temperature")
plt.show()

# 2. Compare the temperatures of two cities for 7 days
days = ['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
city1 = [30,32,31,29,28,27,26]
city2 = [25,26,27,28,30,32,33]
plt.plot(days, city1, label='City A')
plt.plot(days, city2, label='City B')
plt.legend()
plt.title("Temperature of Two Cities")
plt.show()

# 3. Show revenue growth for a company across 6 months
months = ['Jan','Feb','Mar','Apr','May','Jun']
revenue = [5000,6000,7000,8000,9000,10000]
plt.plot(months, revenue)
plt.title("Company Revenue Growth")
plt.show()

# 4. Plot a car’s speed (km/h) over 10 seconds
time = [1,2,3,4,5,6,7,8,9,10]
speed = [0,10,20,30,40,50,55,50,45,40]
plt.plot(time, speed)
plt.title("Car Speed Over Time")
plt.show()

# 5. Plot how electricity usage changes throughout a day
hours = [1,4,8,12,16,20,24]
usage = [2,3,5,7,6,4,3]
plt.plot(hours, usage)
plt.title("Electricity Usage in a Day")
plt.show()

# 6. Display a stock’s price over 10 trading days
days = [1,2,3,4,5,6,7,8,9,10]
price = [150,152,154,158,160,162,161,163,165,168]
plt.plot(days, price)
plt.title("Stock Price Over 10 Days")
plt.show()

# 7. Plot y = x² and y = x³ on the same graph
x = [1,2,3,4,5]
y1 = [i**2 for i in x]
y2 = [i**3 for i in x]
plt.plot(x, y1, label='y = x²')
plt.plot(x, y2, label='y = x³')
plt.legend()
plt.title("y = x² and y = x³")
plt.show()

# 8. Plot a student’s math test scores over 5 tests
tests = [1,2,3,4,5]
scores = [60,70,75,80,90]
plt.plot(tests, scores)
plt.title("Math Test Scores")
plt.show()

# 9. Plot daily website visits over 7 days
days = ['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
visits = [100,120,130,140,150,180,200]
plt.plot(days, visits)
plt.title("Website Visits in a Week")
plt.show()

# 10. Plot a person’s heart rate (BPM) recorded every minute
minutes = [1,2,3,4,5,6,7,8,9,10]
bpm = [72,74,76,78,80,82,81,79,77,75]
plt.plot(minutes, bpm)
plt.title("Heart Rate Over Time")
plt.show()

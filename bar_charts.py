
import matplotlib.pyplot as plt

# 1. Visualize total sales for different products
products = ['A', 'B', 'C', 'D']
sales = [100, 150, 80, 120]
plt.bar(products, sales)
plt.title("Total Sales for Products")
plt.show()

# 2. Show average marks for subjects in a class
subjects = ['Math', 'Science', 'English', 'History', 'Art']
marks = [85, 78, 90, 70, 88]
plt.bar(subjects, marks)
plt.title("Average Marks for Subjects")
plt.show()

# 3. Visualize company revenue over four quarters
quarters = ['Q1', 'Q2', 'Q3', 'Q4']
revenue = [20000, 25000, 30000, 40000]
plt.bar(quarters, revenue)
plt.title("Company Revenue Over Four Quarters")
plt.show()

# 4. Compare rice production across different regions
regions = ['North', 'South', 'East', 'West']
production = [500, 700, 600, 550]
plt.bar(regions, production)
plt.title("Rice Production by Region")
plt.show()

# 5. Show how many employees work in each department
departments = ['HR', 'IT', 'Sales', 'Finance']
employees = [10, 25, 15, 12]
plt.bar(departments, employees)
plt.title("Employees in Each Department")
plt.show()

# 6. Compare ratings of different movies
movies = ['Movie1', 'Movie2', 'Movie3', 'Movie4']
ratings = [4.2, 3.8, 4.5, 4.0]
plt.bar(movies, ratings)
plt.title("Movie Ratings Comparison")
plt.show()

# 7. Display populations of several countries
countries = ['India', 'USA', 'China', 'UK', 'Canada']
population = [1400, 330, 1440, 68, 39]
plt.bar(countries, population)
plt.title("Population of Countries (in Millions)")
plt.show()

# 8. Compare number of online orders for different product categories
categories = ['Electronics', 'Clothes', 'Toys', 'Books']
orders = [250, 180, 120, 90]
plt.bar(categories, orders)
plt.title("Online Orders by Category")
plt.show()

# 9. Compare energy usage of household appliances
appliances = ['Fridge', 'TV', 'AC', 'Washing Machine']
usage = [300, 150, 500, 200]
plt.bar(appliances, usage)
plt.title("Energy Usage by Appliance (kWh)")
plt.show()

# 10. Show how many male and female employees are in a company
gender = ['Male', 'Female']
count = [40, 35]
plt.bar(gender, count)
plt.title("Male and Female Employees")
plt.show()

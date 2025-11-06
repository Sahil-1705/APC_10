
import matplotlib.pyplot as plt

# 1. Age distribution of students
ages = [18, 19, 18, 20, 21, 22, 20, 19, 23, 21, 22, 20]
plt.hist(ages, bins=5, color='skyblue', edgecolor='black')
plt.title("Age Distribution of Students")
plt.show()

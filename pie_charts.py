
import matplotlib.pyplot as plt

# 1. Market share percentages of mobile phone brands
brands = ['Samsung', 'Apple', 'Xiaomi', 'Oppo', 'Vivo']
share = [30, 25, 20, 15, 10]
plt.pie(share, labels=brands, autopct='%1.1f%%')
plt.title("Market Share of Mobile Brands")
plt.show()

# 2. How a person spends their monthly income
categories = ['Rent', 'Food', 'Bills', 'Savings', 'Entertainment']
amount = [30, 25, 15, 20, 10]
plt.pie(amount, labels=categories, autopct='%1.1f%%')
plt.title("Monthly Income Spending")
plt.show()

# import matplotlib.pyplot as plt
# days = ['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
# temp = [30,32,31,29,28,27,26]
# plt.plot(days, temp)
# plt.title("Daily Temperature")
# plt.show()


import matplotlib.pyplot as plt # type: ignore
days = ['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
city1 = [30,32,31,29,28,27,26]
city2 = [25,26,27,28,30,32,33]
plt.plot(days, city1, label='City A')
plt.plot(days, city2, label='City B')
plt.legend()
plt.title("Temperature of Two Cities")
plt.show()

import matplotlib.pyplot as plt
months = ['Jan','Feb','Mar','Apr','May','Jun']
revenue = [5000,6000,7000,8000,9000,10000]
plt.plot(months, revenue)
plt.title("Company Revenue Growth")
plt.show()
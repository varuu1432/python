import matplotlib.pyplot as plt
data = [12, 15, 13, 10, 18, 20, 22, 19, 14, 16, 18, 21, 25, 30, 28]
plt.hist(data, bins=5, color='skyblue', edgecolor='black')
plt.title("Simple Histogram Example")
plt.xlabel("Value Range")
plt.ylabel("Frequency")
plt.show()

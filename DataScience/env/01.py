import matplotlib.pyplot as plt

# Data
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

# Create the plot
plt.plot(x, y, color='red', marker='o', linestyle='-')

# Add labels and title
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.title("Simple Line Plot")

# Show the plot
plt.show()

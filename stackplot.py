import matplotlib.pyplot as plt

days = [1, 2, 3, 4]
python = [2, 3, 4, 5]
java = [1, 2, 2, 3]

plt.stackplot(days, python, java, labels=["Python", "Java"])
plt.legend()
plt.title("Study Hours")
plt.show()
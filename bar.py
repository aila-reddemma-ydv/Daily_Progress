import matplotlib.pyplot as plt

subjects = ["Python", "Java", "SQL"]
students = [80, 65, 90]

plt.bar(subjects, students)
plt.title("Students in Courses")
plt.show()
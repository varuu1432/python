import matplotlib.pyplot as plt
subjects = ['Physics', 'Chemistry', 'Maths', 'Biology', 'English']
marks = [85, 92, 78, 88, 74]
plt.bar(subjects, marks)
plt.title("Student Marks in Different Subjects")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.show()

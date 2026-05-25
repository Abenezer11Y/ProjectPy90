import matplotlib.pyplot as plt

day = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
new_births = [12, 15, 11, 9, 1, 9, 21]

plt.figure(1)
plt.bar(day, new_births, color="green", width=0.7, edgecolor="black")
plt.show()

new_birth = [17, 5, 2, 11, 1, 8, 29]

plt.figure(2)
plt.bar(day, new_birth, color="green", width=0.7, edgecolor="black")
plt.show()

plt.figure(3)
plt.bar(day, new_birth, color="blue", width=0.7)
plt.bar(day, new_births, color="green", width=0.7, edgecolor="black")
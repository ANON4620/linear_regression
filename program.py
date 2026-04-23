
import csv
import matplotlib.pyplot as plt

def cost_function(y_cap, y):
    m = len(y_cap)
    total = 0
    for i in range(m):
        total += ((y_cap[i] - y[i]) ** 2)
    cost = (1 / (2 * m)) * total
    return cost

study_hours = []
score = []

with open('student_performance.csv', mode='r') as file:
    reader = csv.reader(file)
    next(reader)
    i = 0
    for data in reader:
        study_hours.append(float(data[1]))
        score.append(float(data[-2]))
        i += 1
        if i == 100:
            break

# train
w_min = 0
b_min = 0
m = len(score)
c = 1000000
f_wb = []
for w in range(0, 100):
    for b in range(0, 1000):
        f_wb = [0] * m
        for i in range(m):
            f_wb[i] = (w / 10) * float(study_hours[i]) + (b / 10)
        tmp_c = cost_function(f_wb, score)

        if tmp_c < c:
            c = tmp_c
            w_min = w / 10
            b_min = b / 10
            print(c)

print(f"w, b: {w_min}, {b_min}")


f_wb = [0] * m
for i in range(m):
    f_wb[i] = w_min * float(study_hours[i]) + b_min
tmp_c = cost_function(f_wb, score)

# plot
plt.scatter(study_hours, score, marker='x', c='r', label='Actual Values')
combined = list(zip(study_hours, f_wb))
combined.sort()
study_hours_sorted, f_wb = zip(*combined)
plt.plot(study_hours_sorted, f_wb, c='b', label='Predicted Values')
plt.title("Student Performace")
plt.xlabel('Weekly Study Hours')
plt.ylabel('Total Score')
plt.legend()
plt.show()

# predict
x = 5
y = w_min * x + b_min
print(y)
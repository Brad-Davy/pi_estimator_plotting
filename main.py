import random
import matplotlib.pyplot as plt

cm = 1 / 2.54
number_of_points = 100_000

x_points = []
y_points = []

def main_loop(n):
    inside = 0

    for _ in range(n):
        x = random.random()
        y = random.random()

        if x**2 + y**2 < 1:
            x_points.append(x)
            y_points.append(y)
            inside += 1

    return inside

inside = main_loop(number_of_points)
pi_estimation = 4 * inside / number_of_points
output_string = f"Pi ≈ {pi_estimation}"
print(output_string)

fig = plt.figure(figsize=(14*cm, 15*cm))
plt.gca().set_aspect('equal', 'box')
plt.scatter(x_points, y_points, marker='x', color='black')
plt.savefig(f"img/pi_estimator_{number_of_points}.png")

print(output_string)


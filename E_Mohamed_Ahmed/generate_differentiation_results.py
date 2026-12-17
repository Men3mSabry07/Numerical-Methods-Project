
import csv

from E_Mohamed_Ahmed.differentiation import (
    forward_difference,
    backward_difference,
    central_difference,
    second_derivative
)


# Read the shared dataset
x_values = []
y_values = []

with open("data.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        x_values.append(float(row["t_hours"]))
        y_values.append(float(row["temperature_c"]))


# Calculate derivatives using different step sizes
step_sizes = [1, 2, 3]
results = []

for h in step_sizes:

    for i in range(h, len(x_values) - h):

        x = x_values[i]

        forward = forward_difference(x_values, y_values, x, h)
        backward = backward_difference(x_values, y_values, x, h)
        central = central_difference(x_values, y_values, x, h)
        second = second_derivative(x_values, y_values, x, h)

        results.append({
            "time_hours": x,
            "temperature_c": y_values[i],
            "h_hours": h,
            "forward_difference": forward,
            "backward_difference": backward,
            "central_difference": central,
            "second_derivative": second
        })


# Save results to CSV
output_file = "E_Mohamed_Ahmed/differentiation_results.csv"

with open(output_file, "w", newline="") as file:
    fieldnames = results[0].keys()
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(results)


print("Differentiation results generated successfully!")
print("Total calculated rows:", len(results))
print("Output file:", output_file)

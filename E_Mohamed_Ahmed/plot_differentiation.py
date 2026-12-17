
import csv
import matplotlib.pyplot as plt


# Read the original dataset
times = []
temperatures = []

with open("data.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        times.append(float(row["t_hours"]))
        temperatures.append(float(row["temperature_c"]))


# Read differentiation results
results = []

with open("E_Mohamed_Ahmed/differentiation_results.csv", "r", newline="") as file:
    reader = csv.DictReader(file)
    results = list(reader)


# Create two plots
fig, axes = plt.subplots(2, 1, figsize=(12, 9))


# Plot 1: Original temperature data
axes[0].plot(times, temperatures, label="Temperature")
axes[0].set_title("Temperature vs Time")
axes[0].set_xlabel("Time (hours)")
axes[0].set_ylabel("Temperature (C)")
axes[0].legend()
axes[0].grid(True)


# Plot 2: Central Difference for different h values
for h in [1, 2, 3]:

    selected = [
        row for row in results
        if int(row["h_hours"]) == h
    ]

    x = [float(row["time_hours"]) for row in selected]

    y = [
        float(row["central_difference"])
        for row in selected
    ]

    axes[1].plot(x, y, label=f"h = {h}")

axes[1].set_title("Central Difference for Different Step Sizes")
axes[1].set_xlabel("Time (hours)")
axes[1].set_ylabel("Rate of Change (C/hour)")
axes[1].legend()
axes[1].grid(True)


plt.tight_layout()

# Save the figure
plt.savefig("E_Mohamed_Ahmed/differentiation_plot.png", dpi=300)

plt.show()

print("Plot saved successfully!")

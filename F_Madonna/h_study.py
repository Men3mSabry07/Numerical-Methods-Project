import csv
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from integration import trapz, simpson


# Path to the shared dataset (pass another path as the first argument if needed)
data_path = sys.argv[1] if len(sys.argv) > 1 else "data.csv"

# Read the dataset
x = []
y = []

with open(data_path, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        x.append(float(row["t_hours"]))
        y.append(float(row["temperature_c"]))


# Common interval [0, 352]: 352 is divisible by 1, 2 and 4,
# so every step size covers exactly the same time range.
END = 352
steps = [1, 2, 4]

rows = []

for step in steps:
    xs = x[:END + 1:step]
    ys = y[:END + 1:step]

    h = xs[1] - xs[0]
    n = len(xs) - 1

    t_value = trapz(xs, ys)
    s_value = simpson(xs, ys)

    rows.append((h, n, t_value, s_value))


# Reference value: Simpson with the smallest step (h = 1)
reference = rows[0][3]

print("===== Effect of step size h on [0, 352] =====")
print(f"{'h':>3} {'n':>5} {'Trapezoidal':>14} {'Simpson':>14} "
      f"{'|T - ref|':>11} {'|S - ref|':>11}")

for h, n, t_value, s_value in rows:
    print(f"{h:>3.0f} {n:>5} {t_value:>14.4f} {s_value:>14.4f} "
          f"{abs(t_value - reference):>11.4f} "
          f"{abs(s_value - reference):>11.4f}")

# Error estimates from successive step sizes (trapezoidal, order h^2)
t1, t2, t4 = rows[0][2], rows[1][2], rows[2][2]

print()
print("Trapezoidal error estimate (h=1 vs h=2):",round(abs(t1 - t2) / 3, 4), "C.h")
print("Trapezoidal error estimate (h=2 vs h=4):",round(abs(t2 - t4) / 3, 4), "C.h")


# Save the table
with open("h_study_results.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["h_hours", "intervals", "Trapezoidal_C_h","Simpson_C_h", "abs_T_minus_ref", "abs_S_minus_ref"])

    for h, n, t_value, s_value in rows:
        writer.writerow([h, n, t_value, s_value,abs(t_value - reference),abs(s_value - reference)])


# Plot 1: temperature curve with the accumulated area
fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))

axes[0].plot(x, y, color="tab:red", linewidth=1.2)
axes[0].fill_between(x, y, alpha=0.2, color="tab:red")
axes[0].set_xlabel("Time (hours)")
axes[0].set_ylabel("Temperature (°C)")
axes[0].set_title("Temperature Curve and Area Under the Curve")
axes[0].grid(alpha=0.3)

# Plot 2: effect of h on the difference from the reference
hs = [r[0] for r in rows]
axes[1].plot(hs, [abs(r[2] - reference) for r in rows],"o-", label="Trapezoidal")
axes[1].plot(hs, [abs(r[3] - reference) for r in rows],"s-", label="Simpson")
axes[1].set_xlabel("Step size h (hours)")
axes[1].set_ylabel("|result - Simpson(h=1)| (°C·h)")
axes[1].set_title("Effect of step size h")
axes[1].set_xticks(hs)
axes[1].legend()
axes[1].grid(alpha=0.3)

plt.tight_layout()
plt.savefig("integration_plots.png", dpi=150)

print("\nSaved: h_study_results.csv, integration_plots.png")

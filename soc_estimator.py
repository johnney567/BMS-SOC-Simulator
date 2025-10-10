# soc_estimator.py
# BMS SOC Estimator using Coulomb Counting + Voltage Correction

import numpy as np
import matplotlib.pyplot as plt
import os

# Ensure figures directory exists
os.makedirs("figures", exist_ok=True)

# Battery Parameters
nominal_capacity_Ah = 50.0      # Total capacity of Li-ion pack
initial_SOC = 100.0             # Start at full charge
sample_time_hours = 1.0         # Simulation step (per hour)

# Simulated Current Profile (A) over 6 hours
# Positive = discharge, Negative = charge
current_profile_A = [10, 15, 5, 20, -8, -12]

# Store results
soc_values = [initial_SOC]
charge_remaining_Ah = nominal_capacity_Ah * (initial_SOC / 100)

# Simulate over time
for step, current in enumerate(current_profile_A):
    # Coulomb Counting: ΔCharge = I × Δt
    delta_charge_Ah = current * sample_time_hours
    charge_remaining_Ah -= delta_charge_Ah

    # Clamp to battery limits
    charge_remaining_Ah = max(0.0, min(nominal_capacity_Ah, charge_remaining_Ah))

    # Calculate raw SOC
    raw_soc = (charge_remaining_Ah / nominal_capacity_Ah) * 100

    # Apply simple voltage correction logic when current is low (simulating rest)
    if abs(current) < 6:  # Low load or rest condition
        corrected_soc = raw_soc * 0.9 + 5
        soc = max(0.0, min(100.0, corrected_soc))
    else:
        soc = raw_soc

    soc_values.append(soc)

# Plot and save results
plt.figure(figsize=(10, 5))
plt.plot(soc_values, marker='o', linestyle='-', color='b')
plt.title("BMS SOC Estimation Using Coulomb Counting + Voltage Correction")
plt.ylabel("State of Charge (%)")
plt.xlabel("Time (hours)")
plt.xticks(range(7), [f"H{i}" for i in range(7)])
plt.ylim(0, 110)
plt.grid(True)
plt.axhline(y=20, color='r', linestyle='--', label="Low SOC Warning")
plt.legend()
plt.tight_layout()

# Save figure instead of (or in addition to) showing
plt.savefig("figures/soc_estimation.png", dpi=300, bbox_inches='tight')
print("Graph saved to figures/soc_estimation.png")

# Optional: still show the plot (comment out if running headless)
# plt.show()

print("Final SOC:", round(soc_values[-1], 1), "%")



import numpy as np
import matplotlib.pyplot as plt
import csv

# Quadruped Trot Gait Simulation
# Diagonal legs move together

duration = 2.0
samples = 200
time = np.linspace(0, duration, samples)

frequency = 1.0
hip_amplitude = 25       # degrees
knee_amplitude = 35      # degrees

# Diagonal leg phase offsets
leg_phases = {
    "Front Left (FL)": 0,
    "Rear Right (RR)": 0,
    "Front Right (FR)": np.pi,
    "Rear Left (RL)": np.pi
}

gait_data = {}

for leg, offset in leg_phases.items():
    phase = 2 * np.pi * frequency * time + offset

    hip_angle = hip_amplitude * np.sin(phase)
    knee_angle = knee_amplitude * np.maximum(0, np.sin(phase))

    gait_data[leg] = (hip_angle, knee_angle)

# Save gait data to CSV
with open("gait_data.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Time (s)", "Leg", "Hip Angle (deg)", "Knee Angle (deg)"])

    for leg, (hip, knee) in gait_data.items():
        for i in range(samples):
            writer.writerow([
                time[i], leg, hip[i], knee[i]
            ])

# Plot hip and knee angles
fig, axes = plt.subplots(2, 1, figsize=(11, 8))

for leg, (hip, knee) in gait_data.items():
    axes[0].plot(time, hip, label=leg)
    axes[1].plot(time, knee, label=leg)

axes[0].set_title("Quadruped Robot - Hip Joint Angles")
axes[0].set_ylabel("Angle (degrees)")
axes[0].legend()
axes[0].grid(True)

axes[1].set_title("Quadruped Robot - Knee Joint Angles")
axes[1].set_xlabel("Time (seconds)")
axes[1].set_ylabel("Angle (degrees)")
axes[1].legend()
axes[1].grid(True)

plt.tight_layout()
plt.savefig("quadruped_gait_angles.png", dpi=300)
plt.show()

print("Quadruped trot gait simulation completed!")
print("Files created: gait_data.csv and quadruped_gait_angles.png")

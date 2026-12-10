import numpy as np

score = np.array([
    [56, 78, 90],
    [45, 88, 67],
    [90, 92, 85],
    [33, 40, 58]
])

avg = np.mean(score, axis=1)

print("Student Averages:", avg)

indices = np.where(avg >= 70)

print("Student Row Indices:", indices[0])

score[:, 0] = np.minimum(score[:, 0] + 5, 100)

print("New First Column:", score[:, 0])

highest = np.max(score, axis=0)

print("Highest Marks:", highest)
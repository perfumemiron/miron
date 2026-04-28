import numpy as np

# Step 1: Define the point in homogeneous form
P = np.array([[2],
              [1],
              [1]])

# Step 2: Rotation matrix (90 degrees)
R = np.array([[0, -1, 0],
              [1,  0, 0],
              [0,  0, 1]])

# Step 3: Translation matrix (3,2)
T = np.array([[1, 0, 3],
              [0, 1, 2],
              [0, 0, 1]])

# Step 4: Apply rotation
P_rotated = np.dot(R, P)

# Step 5: Apply translation
P_final = np.dot(T, P_rotated)

# Step 6: Print result
print("Final Point:", (P_final[0][0], P_final[1][0]))
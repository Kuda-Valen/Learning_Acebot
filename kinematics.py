import time
import math

# 1. Physical Robot Parameters (Directly from your sketch!)
WHEEL_RADIUS = 0.03  # r in meters
L = 0.07             # Center to axle in meters
W = 0.075            # Center to wheel centerline in meters

# 2. Path & Timing Configurations
DT = 0.01            # Time step size (10ms)
PHASE_1_DURATION = 1.4  # Move Forward
PHASE_2_DURATION = 0.6  # Strafe Right
TOTAL_TIME = PHASE_1_DURATION + PHASE_2_DURATION

# 3. Initialize Robot Pose [x, y, yaw]
x, y, yaw = 0.0, 0.0, 0.0

# Initialize total accumulated wheel rotations (in radians)
theta = [0.0, 0.0, 0.0, 0.0]  # [M1, M2, M3, M4]

print(f"{'Time (s)':<10} | {'X (m)':<10} | {'Y (m)':<10} | {'M1 (rad)':<10} | {'M2 (rad)':<10} | {'M3 (rad)':<10} | {'M4 (rad)':<10}")
print("-" * 85)

# 4. Simulation Loop (Time stepping from 0.0s to 2.0s)
steps = int(TOTAL_TIME / DT)
for step in range(steps + 1):
    current_time = step * DT
    
    # Determine target velocities based on phase
    if current_time <= PHASE_1_DURATION:
        # Phase 1: Move Forward
        vx = 0.5 / PHASE_1_DURATION  # ~0.3571 m/s
        vy = 0.0
        wz = 0.0
    else:
        # Phase 2: Strafe Right
        vx = 0.0
        vy = 0.2 / PHASE_2_DURATION  # ~0.3333 m/s
        wz = 0.0
        
    # Inverse Kinematics: Calculate angular velocity (rad/s) for each wheel
    w1 = (vx - vy - (L + W)*wz) / WHEEL_RADIUS  # Front-Left
    w2 = (vx + vy - (L + W)*wz) / WHEEL_RADIUS  # Rear-Left
    w3 = (vx + vy + (L + W)*wz) / WHEEL_RADIUS  # Front-Right
    w4 = (vx - vy + (L + W)*wz) / WHEEL_RADIUS  # Rear-Right
    
    # Numerical Integration: Update robot coordinates
    x += vx * DT
    y += vy * DT
    yaw += wz * DT
    
    # Integrate individual wheel angular displacements (Theta = omega * dt)
    theta[0] += w1 * DT
    theta[1] += w2 * DT
    theta[2] += w3 * DT
    theta[3] += w4 * DT
    
    # Print a status update every 0.2 seconds to track the path progress
    if step % 20 == 0 or step == steps:
        print(f"{current_time:<10.2f} | {x:<10.4f} | {y:<10.4f} | {theta[0]:<10.2f} | {theta[1]:<10.2f} | {theta[2]:<10.2f} | {theta[3]:<10.2f}")
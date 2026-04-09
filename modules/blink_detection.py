import numpy as np

# Eye landmark indices (MediaPipe full eye)
LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [362, 385, 387, 263, 373, 380]

# Function to calculate distance
def euclidean_distance(p1, p2):
    return np.linalg.norm(np.array(p1) - np.array(p2))

# Eye Aspect Ratio (EAR)
def calculate_ear(eye_points):
    # vertical distances
    A = euclidean_distance(eye_points[1], eye_points[5])
    B = euclidean_distance(eye_points[2], eye_points[4])
    
    # horizontal distance
    C = euclidean_distance(eye_points[0], eye_points[3])
    
    # EAR formula
    ear = (A + B) / (2.0 * C)
    return ear
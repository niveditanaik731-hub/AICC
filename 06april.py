# Assignment (06/04/2026) - Image as Numbers
# Demonstrating image as numerical arrays without a file

import numpy as np

# Step 1: Create a dummy 3x3 image with 3 channels (RGB)
img = np.array([
    [[255, 0, 0], [0, 255, 0], [0, 0, 255]],   # Red, Green, Blue
    [[125, 125, 0], [0, 125, 125], [125, 0, 125]], # Mixed colors
    [[200, 200, 200], [100, 50, 25], [0, 0, 0]]    # Gray, Brownish, Black
])

# Step 2: Print shape
print("Image Shape:", img.shape)   # (rows, cols, channels)

# Step 3: Print pixel values
print("Pixel at (0,0):", img[0,0])   # Top-left pixel (Red)

# Step 4: Separate channels
red_channel = img[:,:,0]
green_channel = img[:,:,1]
blue_channel = img[:,:,2]

print("Red channel:\n", red_channel)
print("Green channel:\n", green_channel)
print("Blue channel:\n", blue_channel)

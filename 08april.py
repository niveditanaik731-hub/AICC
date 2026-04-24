# Assignment (08/04/2026) - Image Filter Lab
# Apply grayscale, blur, and edge detection using OpenCV

import cv2
import matplotlib.pyplot as plt

# Step 1: Load image
img = cv2.imread("sample.jpg")   # replace with your image filename

# Step 2: Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Step 3: Apply blur
blur = cv2.GaussianBlur(img, (7,7), 0)

# Step 4: Detect edges
edges = cv2.Canny(img, 100, 200)

# Step 5: Show results
titles = ["Original", "Grayscale", "Blurred", "Edges"]
images = [cv2.cvtColor(img, cv2.COLOR_BGR2RGB), gray, cv2.cvtColor(blur, cv2.COLOR_BGR2RGB), edges]

plt.figure(figsize=(10,8))
for i in range(4):
    plt.subplot(2,2,i+1)
    plt.imshow(images[i], cmap="gray")
    plt.title(titles[i])
    plt.axis("off")
plt.show()

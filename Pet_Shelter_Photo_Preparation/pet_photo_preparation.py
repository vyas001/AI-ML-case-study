
import cv2 as cv
import numpy as np
import os

# Create output folder
os.makedirs("output_images", exist_ok=True)

# Q1: Load colour image and grayscale image
img = cv.imread('dog.jpg')

# Q3: Check whether image is loaded successfully
if img is None:
    print("Error: Image not found. Check the file name and path.")
    exit()

gray_img = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

print("Color image shape:", img.shape)
print("Gray image shape:", gray_img.shape)

# Q2: Print pixel values at coordinate [100, 150]
if img.shape[0] > 100 and img.shape[1] > 150:
    print("Color image coordinate value (BGR):", img[100, 150])
    print("Gray image coordinate value:", gray_img[100, 150])
else:
    print("Image is too small for coordinate [100, 150].")


# Q4: Resize images to different dimensions
# INTER_AREA is suitable for shrinking images.
# INTER_CUBIC is suitable for enlarging images.

resized_100 = cv.resize(img, (100, 100), interpolation=cv.INTER_AREA)
resized_300 = cv.resize(img, (300, 300), interpolation=cv.INTER_CUBIC)
resized_600 = cv.resize(img, (600, 600), interpolation=cv.INTER_CUBIC)

# Q5: Resize with a different aspect ratio
# This will stretch or squash the original image.
resized = cv.resize(img, (500, 100))


# Q6: Apply blur with different kernel sizes
# Larger kernels produce stronger blur.

blur_3 = cv.blur(img, (3, 3))
blur_9 = cv.blur(img, (9, 9))
blur_21 = cv.blur(img, (21, 21))


# Q7: Canny edge detection with different thresholds
# Canny works on grayscale images.

canny_1 = cv.Canny(gray_img, 50, 100)
canny_2 = cv.Canny(gray_img, 100, 200)
canny_3 = cv.Canny(gray_img, 200, 300)


# Q8: Compare Canny on original and blurred images
# Blurring reduces noise and can produce cleaner edges.

blur_gray = cv.blur(gray_img, (3, 3))
canny_original = cv.Canny(gray_img, 50, 100)
canny_blur = cv.Canny(blur_gray, 50, 100)


# Q9: Create black and white images using NumPy

white_img = np.ones((200, 200), dtype=np.uint8) * 255
black_img = np.zeros((200, 200), dtype=np.uint8)


# Q10: Create diagonal image using np.eye and apply Canny

diagonal_img = 255 * np.eye(200, dtype=np.uint8)
diagonal_canny = cv.Canny(diagonal_img, 50, 100)


# Save all output images in a separate folder

images = {
    "resized_100.jpg": resized_100,
    "resized_300.jpg": resized_300,
    "resized_600.jpg": resized_600,
    "resized_500x100.jpg": resized,
    "blur_3.jpg": blur_3,
    "blur_9.jpg": blur_9,
    "blur_21.jpg": blur_21,
    "canny_50_100.jpg": canny_1,
    "canny_100_200.jpg": canny_2,
    "canny_200_300.jpg": canny_3,
    "canny_original.jpg": canny_original,
    "canny_blur.jpg": canny_blur,
    "white_image.jpg": white_img,
    "black_image.jpg": black_img,
    "diagonal_image.jpg": diagonal_img,
    "diagonal_canny.jpg": diagonal_canny
}

for filename, image in images.items():
    cv.imwrite(os.path.join("output_images", filename), image)

print("\nAll images processed and saved successfully!")
print("Check the output_images folder.")

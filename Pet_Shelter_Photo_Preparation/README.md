Q1. Loading Colour and Grayscale Images

Loaded the original image using cv.imread().

Converted the colour image into grayscale using cv.cvtColor().

Printed the shapes of both images.

Observation:

A colour image has 3 channels (Blue, Green, Red – BGR).

A grayscale image has only 1 channel, representing intensity values.

Q2. Accessing Pixel Values

Accessed the pixel at coordinate [100, 150] in both images.

Observation:

The colour image returns three values representing B, G, and R.

The grayscale image returns a single intensity value.

Q3. Handling Incorrect Image Paths

Checked whether the image was loaded successfully using if img is None.

Observation:

If the image path or filename is incorrect, cv.imread() returns None. Checking this prevents errors when accessing image properties or performing image processing operations.

Q4. Image Resizing

Resized the original image into three different dimensions:

100 × 100

300 × 300

600 × 600

Observation:

Smaller images require less storage and processing.

Enlarging an image may reduce its visual quality because new pixels are interpolated.

Image dimensions can be selected according to the input requirements of a machine learning model.

Q5. Resizing with a Different Aspect Ratio

Resized the image to 500 × 100 pixels.

Observation:

Changing the aspect ratio without maintaining the original proportions stretches or compresses the image, causing distortion.

Q6. Image Blurring

Applied average blur using three different kernel sizes:

3 × 3

9 × 9

21 × 21

Observation:

Increasing the kernel size produces stronger blurring. Blurring reduces noise and fine details in an image.

Q7. Canny Edge Detection

Applied Canny edge detection using three threshold combinations:

50 and 100

100 and 200

200 and 300

Observation:

Different threshold values affect which edges are detected. Lower thresholds can detect more edges, while higher thresholds generally detect fewer, stronger edges.

Q8. Canny Edge Detection on Original and Blurred Images

Applied Canny edge detection to:

The original grayscale image.

The blurred grayscale image.

Observation:

Blurring can reduce noise and unwanted edges before edge detection. However, excessive blurring may remove important details and edges.

Q9. Creating Black and White Images

Created two 200 × 200 pixel images using NumPy:

A black image with pixel value 0.

A white image with pixel value 255.

Observation:

An 8-bit grayscale image uses values from 0 to 255, where 0 represents black and 255 represents white.

Q10. Creating a Diagonal Image and Applying Canny

Created a diagonal image using np.eye().

Applied Canny edge detection to identify its edges.

Observation:

The diagonal pattern creates a simple image structure that can be used to understand how edge detection identifies boundaries.
import cv2
import numpy as np

def apply_median_filter(image_path, kernel_size):
    """
    Applies a median filter to an image to reduce noise.

    Args:
        image_path (str): The path to the input image.
        kernel_size (int): The size of the filter's kernel (must be an odd integer).

    Returns:
        numpy.ndarray: The filtered image.
    """
    # Check if kernel size is odd
    if kernel_size % 2 == 0:
        raise ValueError("Kernel size must be an odd integer.")

    # Read the image
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(f"Error: No image found at {image_path}")

    # Convert the image to grayscale to simplify the filtering process
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Get image dimensions
    height, width = gray_img.shape

    # Create a new image to store the filtered result
    filtered_img = np.zeros_like(gray_img)

    # Calculate the padding size
    pad = kernel_size // 2

    # Iterate over each pixel in the image
    for i in range(pad, height - pad):
        for j in range(pad, width - pad):
            # Extract the neighborhood region
            neighborhood = gray_img[i - pad:i + pad + 1, j - pad:j + pad + 1]
            
            # Compute the median of the neighborhood
            median_value = np.median(neighborhood)
            
            # Assign the median value to the new image
            filtered_img[i, j] = median_value
            
    return filtered_img

if __name__ == '__main__':
    filtered = apply_median_filter('data/img2.jpg', 3)
    cv2.imwrite('data/filtered_image.jpg', filtered)
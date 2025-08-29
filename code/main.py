import cv2
from nonlinear_filters import apply_median_filter

def main():
    import os
    print("Current working directory:", os.getcwd())
    """
    Main function to run the median filtering process.
    It loads an image, applies the filter, and saves the output.
    """
    # --- Configuration ---
    input_image_path = 'code/data/images.jpeg'
    output_dir = 'results'
    kernel_size = 5  # Choose an odd number

    # Create the results directory if it doesn't exist
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    try:
        # Apply the median filter
        print("Applying median filter...")
        filtered_image = apply_median_filter(input_image_path, 3)

        # Construct output file path
        base_name = os.path.basename(input_image_path).split('.')[0]
        output_image_path = os.path.join(output_dir, f'{base_name}_median_filtered.jpg')

        # Save the filtered image
        cv2.imwrite(output_image_path, filtered_image)
        print(f"Successfully saved filtered image to {output_image_path}")

        # Display the images for comparison (optional)
        original_img = cv2.imread(input_image_path)
        cv2.imshow('Original Image', original_img)
        cv2.imshow('Median Filtered Image', filtered_image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

    except FileNotFoundError as e:
        print(e)
    except ValueError as e:
        print(e)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
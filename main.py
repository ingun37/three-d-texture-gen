import os
from PIL import Image


def create_grayscale_progression():
    # 1. Take input for image path
    img_path = input("Enter the path to the image: ").strip()

    try:
        img = Image.open(img_path)
    except Exception as e:
        raise ValueError(f"Could not open image: {e}")

    # Check if image is PNG and RGBA
    # Note: image.format is 'PNG' if opened from a file, image.mode is 'RGBA'
    if img.format != 'PNG' or img.mode != 'RGBA':
        raise ValueError("The image must be a PNG with RGBA channels.")

    # 2. Take input for N
    try:
        n = int(input("Enter the number of images (N): "))
        if n <= 0:
            raise ValueError
    except ValueError:
        raise ValueError("N must be a positive integer.")

    # 3. Take input for output directory
    out_dir = input("Enter the output directory path: ").strip()
    if not os.path.exists(out_dir):
        os.makedirs(out_dir)

    # Prepare the grayscale version (preserving alpha)
    # .convert("L") creates a grayscale version, but we need it back in RGBA 
    # to blend it with the original.
    grayscale_rgba = img.convert("L").convert("RGBA")

    # 4. Create and save N images
    for i in range(n):
        # Calculate alpha for blending: 0.0 (original) to 1.0 (fully gray)
        # i / (n - 1) ensures the last image (i = n-1) is fully grayscale
        alpha = i / (n - 1) if n > 1 else 1.0

        # blend(im1, im2, alpha) calculates: im1 * (1 - alpha) + im2 * alpha
        blended_img = Image.blend(img, grayscale_rgba, alpha)

        # Save image as i.png (adjusting to 0.png to (N-1).png logic or 1 to N)
        # User asked for 0.png ~ N.png which implies N+1 images, 
        # but usually N images means indices 0 to N-1. 
        # I'll stick to N total images.
        save_path = os.path.join(out_dir, f"{i}.png")
        blended_img.save(save_path)
        print(f"Saved: {save_path}")


if __name__ == '__main__':
    try:
        create_grayscale_progression()
    except Exception as e:
        print(f"Error: {e}")
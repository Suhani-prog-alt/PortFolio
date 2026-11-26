from PIL import Image
import os

def crop_image(input_path, output_path):
    # Open the image
    img = Image.open(input_path)
    
    # Get original dimensions
    width, height = img.size
    
    # Determine the size of the square (we'll use the smaller dimension)
    # The image is 1080x1080, but the person is slightly off-center
    # The head starts around y=200, ends around y=500
    # Let's crop a square around the person
    
    # Let's crop a 800x800 square starting from x=140, y=100
    left = 140
    top = 100
    right = left + 800
    bottom = top + 800
    
    # Crop the image
    cropped_img = img.crop((left, top, right, bottom))
    
    # Resize to an appropriate web size to save bandwidth
    resized_img = cropped_img.resize((400, 400), Image.Resampling.LANCZOS)
    
    # Save the output
    resized_img.save(output_path, quality=85)
    print(f"Successfully saved cropped profile picture to {output_path}")

if __name__ == "__main__":
    # We will pass the input path from the terminal command wrapper and save it directly to the portfolio dir
    import sys
    if len(sys.argv) > 1:
        crop_image(sys.argv[1], r"c:\Users\HP\OneDrive\Documents\Resume\PortFolio\profile.png")
    else:
        print("Please provide the image path as an argument")

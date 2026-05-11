from PIL import Image

# Open image
img = Image.open("sample.jpg")

# Flip horizontally
flipped_horizontal = img.transpose(Image.FLIP_LEFT_RIGHT)
flipped_horizontal.save("flipped_horizontal.jpg")

# Flip vertically
flipped_vertical = img.transpose(Image.FLIP_TOP_BOTTOM)
flipped_vertical.save("flipped_vertical.jpg")

print("Image flipped successfully.")

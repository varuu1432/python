from PIL import Image

# Open image
img = Image.open("sample.jpg")

# Rotate image
rotated_img = img.rotate(45)

# Save image
rotated_img.save("rotated_image.jpg")

print("Image rotated successfully.")

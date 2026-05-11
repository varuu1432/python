from PIL import Image

# Open image
img = Image.open("sample.jpg")

# Display original size
print("Original Size:", img.size)

# Resize image
scaled_img = img.resize((300, 300))

# Save image
scaled_img.save("scaled_image.jpg")

# Display new size
print("Scaled Size:", scaled_img.size)

print("Image scaled successfully.")

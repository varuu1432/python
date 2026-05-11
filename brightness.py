from PIL import Image, ImageEnhance

# Open image
img = Image.open("sample.jpg")

# Adjust brightness
brightness_enhancer = ImageEnhance.Brightness(img)
bright_img = brightness_enhancer.enhance(1.5)

bright_img.save("bright_image.jpg")

# Adjust contrast
contrast_enhancer = ImageEnhance.Contrast(img)
contrast_img = contrast_enhancer.enhance(2.0)

contrast_img.save("contrast_image.jpg")

print("Brightness and contrast adjustment completed successfully.")

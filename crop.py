from PIL import Image
img = Image.open("sample.jpg")
crop_area = (50, 50, 300, 300)
cropped_img = img.crop(crop_area)
cropped_img.save("cropped_image.jpg")
print("Image cropped successfully.")

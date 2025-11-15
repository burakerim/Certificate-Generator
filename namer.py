# This programe writes list of names to an image and saves as new image
# Usefull for certificate generation using individual names
# Requires PIL library
from PIL import Image, ImageDraw, ImageFont

# Read names from a .txt file
# Each name should be on a new line
with open('names.txt', 'r', encoding='utf-8') as file:
    names = file.read().splitlines()

# Load the certificate template image
# Make sure 'sertifika.jpg' is in the same directory as this script
sert_img = Image.open('example.jpg') # Write your template image name here
for name in names:
    img = sert_img.copy()
    draw = ImageDraw.Draw(img)
    font = ImageFont.truetype("/Users/macbook/Library/Fonts/Feminista.otf", 140) # Write your font path here
    text_width, text_height = draw.textsize(name, font=font)
    text_x = (img.width - text_width) // 2 # Center the text horizontally
    text_y = (img.height + text_height) // 2 # Center the text vertically
    draw.text((text_x, text_y), name, font=font, fill=(255, 0, 0)) # Text color in RGB
    img.save(f"{name}.jpg")
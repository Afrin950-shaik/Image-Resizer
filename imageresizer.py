import os
import shutil
from PIL import Image

Path=input("Please enter the full path of image you want to resize: ")


if not os.path.isfile(Path):
    print("Sorry file is not found , please try again.")
    exit()

input_folder='input_images'
os.makedirs(input_folder,exist_ok=True)

filename=os.path.basename(Path)
input_image_path=os.path.join(input_folder,filename)
shutil.copy(Path,input_image_path)
print(f"Image is saved in '{input_folder}' folder.")

output_folder='output_images'
os.makedirs(output_folder,exist_ok=True)

try:
    resize_width=int(input("Enter width (in pixels): "))
    resize_heigth=int(input("Enter heigth (in pixels): "))
except:
    print("Width and heigth should be in number :")
    exit()


img=Image.open(input_image_path)
img=img.resize((resize_width,resize_heigth))

output_image_path=os.path.join(output_folder,filename)
img.save(output_image_path)
print(f"Resized image is save in '{output_folder}' folder.")

print("Image resizing completed successfully.")
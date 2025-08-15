#  Image Resizer - Python

A simple Python script that resizes an image to a user-defined width and height.  
It copies the original image into an `input_images` folder and saves the resized version into an `output_images` folder.  

---

##  Features
- Ask user for an **image path** directly from their system.  
- Automatically copies the image into an `input_images` folder.  
- Resize the image to custom **width** and **height**.  
- Save the resized image into `output_images` folder.  
- Supports multiple formats: JPG, PNG, WEBP, etc.

---

##  Project Structure
```
ImageResizer/
│
├── imageresizer.py   # Main Python script
├── input_images/     # Original images (auto-created)
├── output_images/    # Resized images (auto-created)
└── README.md         # Project documentation
```

---

##  Requirements
- Python 3.x  
- [Pillow](https://pillow.readthedocs.io/en/stable/) library for image processing  

Install Pillow using:
```bash
pip install pillow
```

---

##  How to Run
1. Open terminal or PowerShell.  
2. Navigate to the project folder:
   ```bash
   cd path/to/ImageResizer
   ```
3. Run the script:
   ```bash
   python imageresizer.py
   ```
4. Enter:
   - **Full path** of the image you want to resize  
   - **Width** and **Height** in pixels  

---

##  Example
**Input:**
```
Please enter the full path of image you want to resize: C:\Users\User\Pictures\photo.jpg
Enter width (in pixels): 800
Enter height (in pixels): 600
```

**Output:**
```
Image is saved in 'input_images' folder.
Resized image is saved in 'output_images' folder.
Image resizing completed successfully.
```

---

##  License
This project is free to use for personal and educational purposes.  

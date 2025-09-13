import os
import random
from io import BytesIO
from rembg import remove
from PIL import Image

input_folder = "input_images"
background_folder = "backgrounds"
output_folder = "output_images"
os.makedirs(output_folder, exist_ok=True)

print(f"Current working directory: {os.getcwd()}")
print(f"Looking for backgrounds folder at: {os.path.abspath(background_folder)}")
print(f"Background folder exists: {os.path.exists(background_folder)}")

if os.path.exists(background_folder):
    all_files = os.listdir(background_folder)
    print(f"All files in backgrounds folder: {len(all_files)} files")
    print(f"File extensions found: {set([f.split('.')[-1].lower() for f in all_files if '.' in f])}")
else:
    print("ERROR: 'backgrounds' folder not found!")
    exit()

backgrounds = [os.path.join(background_folder, f) for f in os.listdir(background_folder) 
               if f.lower().endswith(('png','jpg','jpeg','jfif'))]

print(f"Found {len(backgrounds)} background images")
print(f"Background files: {[os.path.basename(bg) for bg in backgrounds[:3]]}...")  # Show first 3

if not backgrounds:
    print("No background images found")
    exit()

for file_name in os.listdir(input_folder):
    if not file_name.lower().endswith(('png', 'jpg', 'jpeg', 'jfif')):
        continue
    
    input_path = os.path.join(input_folder, file_name)
    output_path = os.path.join(output_folder, file_name)
    
    try:
        with open(input_path, "rb") as inp_file:
            subject = remove(inp_file.read())
        subject_img = Image.open(BytesIO(subject)).convert("RGBA")
        
        bg_path = random.choice(backgrounds)
        bg_img = Image.open(bg_path).convert("RGBA")
        bg_img = bg_img.resize(subject_img.size)
        
        final_img = Image.alpha_composite(bg_img, subject_img)
        
        if output_path.lower().endswith(('jpg', 'jpeg', 'jfif')):
            final_img = final_img.convert('RGB')
        
        final_img.save(output_path)
        print(f"Processed: {file_name}")
        
    except Exception as e:
        print(f"Error processing {file_name}: {str(e)}")

print("Done")

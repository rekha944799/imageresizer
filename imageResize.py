from PIL import Image
import os
import os
print("RUNNING FROM:", os.getcwd())
BASE_DIR=os.path.dirname(os.path.abspath(__file__))

input_folder = "input_images"
output_folder = "output_images"

NEW_WIDTH = 500
NEW_HEIGHT = 300

# create folders if not exist
if not os.path.exists(input_folder):
    os.mkdir(input_folder)

if not os.path.exists(output_folder):
    os.mkdir(output_folder)

# loop through all files
for file in os.listdir(input_folder):
    try:
        file_path = os.path.join(input_folder, file)

        # open image
        img = Image.open(file_path)

        # resize image ✅
        resized_img = img.resize((NEW_WIDTH, NEW_HEIGHT))

        # change format
        new_name = os.path.splitext(file)[0] + ".png"

        # save image
        save_path = os.path.join(output_folder, new_name)
        resized_img.save(save_path)

        print(f"✅ Processed: {file}")

    except Exception as e:
        print(f"❌ Skipped {file} | Error: {e}")

print("\n🎉 All images processed successfully!")
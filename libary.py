import os
import requests

# Step 1: Ask user for image URL
url = input("Enter the image URL: ")

# Step 2: Create folder if it doesn’t exist
folder_name = "Fetched_Images"
os.makedirs(folder_name, exist_ok=True)

try:
    # Step 3: Try to download the image
    response = requests.get(url)
    response.raise_for_status()  # stop if there’s an HTTP error

    # Step 4: Extract filename or give a default name
    filename = url.split("/")[-1]
    if not filename:
        filename = "downloaded_image.jpg"

    # Step 5: Save the image in binary mode
    file_path = os.path.join(folder_name, filename)
    with open(file_path, "wb") as f:
        f.write(response.content)

    print(f"✅ Image saved successfully as {file_path}")

except requests.exceptions.RequestException as e:
    print("❌ Error fetching the image:", e)

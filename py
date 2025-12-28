import requests
import os

def fetch_and_share_image():
    # 1. Community: Prompt the user for a URL
    url = input("Please enter the URL of the image you wish to fetch: ")
    
    # 2. Practicality: Ensure the directory exists
    folder_name = "Fetched_Images"
    os.makedirs(folder_name, exist_ok=True)
    
    try:
        # 3. Connection: Respectfully request the resource
        # We use a timeout to ensure our program doesn't hang indefinitely
        response = requests.get(url, stream=True, timeout=10)
        
        # 4. Respect: Check for HTTP errors (like 404 or 500)
        response.raise_for_status()
        
        # Extract filename from URL (e.g., image.jpg)
        filename = os.path.basename(url)
        if not filename or "." not in filename:
            filename = "downloaded_image.jpg"
            
        file_path = os.path.join(folder_name, filename)
        
        # 5. Sharing: Save the image in binary mode
        with open(file_path, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)
                
        print(f"🎉 Success! The image has been shared to: {file_path}")

    except requests.exceptions.HTTPError as errh:
        print(f"❌ Respectful Error: An HTTP error occurred: {errh}")
    except requests.exceptions.ConnectionError:
        print("❌ Respectful Error: Could not connect to the global community. Check your internet.")
    except requests.exceptions.Timeout:
        print("❌ Respectful Error: The connection timed out.")
    except Exception as e:
        print(f"⚠️ An unexpected issue occurred: {e}")

if __name__ == "__main__":
    fetch_and_share_image()

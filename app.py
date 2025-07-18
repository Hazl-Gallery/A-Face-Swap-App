import streamlit as st
import requests
import base64
from PIL import Image
import io
import os

st.set_page_config(page_title="Batch Face Swap App", layout="wide")
st.title("Batch Face Swap Application")

# Create two columns for image upload
col1, col2 = st.columns(2)

with col1:
    st.subheader("Upload Swap Image")
    swap_image = st.file_uploader("Choose the face to swap from", type=['jpg', 'jpeg', 'png'])
    if swap_image:
        st.image(swap_image, caption="Swap Image", use_column_width=True)

with col2:
    st.subheader("Upload Input Images")
    input_images = st.file_uploader("Choose the target images", type=['jpg', 'jpeg', 'png'], accept_multiple_files=True)
    if input_images:
        st.write(f"Selected {len(input_images)} images for processing")
        # Display a sample of uploaded images (up to 3)
        cols = st.columns(min(3, len(input_images)))
        for idx, col in enumerate(cols):
            if idx < len(input_images):
                with col:
                    st.image(input_images[idx], caption=f"Input Image {idx + 1}", use_column_width=True)

def encode_image_to_base64(image_file):
    if image_file is not None:
        # Read the file into bytes
        bytes_data = image_file.getvalue()
        # Encode to base64
        base64_str = base64.b64encode(bytes_data).decode('utf-8')
        # Get file extension, defaulting to jpg if not available
        file_ext = "jpg"
        if hasattr(image_file, 'type') and image_file.type:
            file_ext = image_file.type.split('/')[-1]
        return f"data:image/{file_ext};base64,{base64_str}"
    return None

def face_swap_request(swap_image_data, input_image_data):
    # Use environment variable for Docker, fallback for local development
    url = os.getenv("FACE_SWAP_API_URL", "http://localhost:5000/predictions")
    
    headers = {
        "Content-Type": "application/json"
    }
    
    payload = {
        "input": {
            "swap_image": swap_image_data,
            "input_image": input_image_data
        }
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        
        # Check for successful status codes (2xx)
        if response.status_code >= 200 and response.status_code < 300:
            return response.json()
        else:
            st.error(f"API request failed with status {response.status_code}: {response.text}")
            return None
            
    except requests.exceptions.Timeout:
        st.error("Request timed out. The face swap service may be overloaded.")
        return None
    except requests.exceptions.ConnectionError:
        st.error("Could not connect to face swap service. Please check if the service is running.")
        return None
    except requests.exceptions.RequestException as e:
        st.error(f"Request failed: {str(e)}")
        return None
    except Exception as e:
        st.error(f"Unexpected error: {str(e)}")
        return None

# Create a button to perform batch face swap
if st.button("Perform Batch Face Swap"):
    if swap_image is None or not input_images:
        st.error("Please upload both swap image and at least one input image!")
    else:
        # Encode swap image once
        swap_image_data = encode_image_to_base64(swap_image)
        
        # Create a progress bar
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        # Create a container for results
        results_container = st.container()
        with results_container:
            st.subheader("Results")
            # Calculate number of columns needed (max 3 per row)
            num_cols = min(3, len(input_images))
            results_cols = st.columns(num_cols)
            
            # Process each image
            for idx, input_image in enumerate(input_images):
                # Update progress
                progress = (idx + 1) / len(input_images)
                progress_bar.progress(progress)
                status_text.text(f"Processing image {idx + 1} of {len(input_images)}...")
                
                # Encode input image
                input_image_data = encode_image_to_base64(input_image)
                
                # Make the API request
                result = face_swap_request(swap_image_data, input_image_data)
                
                if result and result.get("status") == "succeeded" and result.get("output"):
                    try:
                        # Get the base64 image string
                        img_data = result["output"]
                        
                        # Remove the header if it exists
                        if "," in img_data:
                            img_data = img_data.split(",")[1]
                        
                        # Decode the base64 string
                        img_bytes = base64.b64decode(img_data)
                        
                        # Convert to PIL Image
                        result_image = Image.open(io.BytesIO(img_bytes))
                        
                        # Display the result in the appropriate column
                        col_idx = idx % num_cols
                        with results_cols[col_idx]:
                            st.image(result_image, caption=f"Result {idx + 1}", use_column_width=True)
                    except Exception as e:
                        col_idx = idx % num_cols
                        with results_cols[col_idx]:
                            st.error(f"Failed to process result for image {idx + 1}: {str(e)}")
                else:
                    col_idx = idx % num_cols
                    with results_cols[col_idx]:
                        st.error(f"Failed to process image {idx + 1}")
            
            # Complete the progress bar
            progress_bar.progress(1.0)
            status_text.text("Processing complete!")

            
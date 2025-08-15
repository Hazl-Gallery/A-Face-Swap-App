# Building a Batch Face Swap App with Streamlit

In this tutorial, we'll walk through how to build a **Batch Face Swap Application** using [Streamlit](https://streamlit.io/), Python, and a face swap API. We'll break down each block of code so you can understand how the app works and how to build it yourself.

---

## 1. Importing Required Libraries

```python
import streamlit as st
import requests
import base64
from PIL import Image
import io
import os
```

**Explanation:**
- `streamlit` is used to build the web interface.
- `requests` is for making HTTP requests to the face swap API.
- `base64` is for encoding images to base64 strings (required by the API).
- `PIL.Image` and `io` are for image processing and handling image bytes.
- `os` is for accessing environment variables (useful for API URLs).

---

## 2. Setting Up the Streamlit Page

```python
st.set_page_config(page_title="Batch Face Swap App", layout="wide")
st.title("Batch Face Swap Application")
```

**Explanation:**
- Sets the page title and layout to wide for a better user experience.
- Adds a main title to the app.

---

## 3. Creating Image Upload Columns

```python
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
        cols = st.columns(min(3, len(input_images)))
        for idx, col in enumerate(cols):
            if idx < len(input_images):
                with col:
                    st.image(input_images[idx], caption=f"Input Image {idx + 1}", use_column_width=True)
```

**Explanation:**
- Creates two columns: one for uploading the face to swap (`swap_image`), and one for uploading the target images (`input_images`).
- Displays the uploaded images for preview.
- Allows multiple target images to be uploaded and previews up to 3 of them.

---

## 4. Encoding Images to Base64

```python
def encode_image_to_base64(image_file):
    if image_file is not None:
        bytes_data = image_file.getvalue()
        base64_str = base64.b64encode(bytes_data).decode('utf-8')
        file_ext = "jpg"
        if hasattr(image_file, 'type') and image_file.type:
            file_ext = image_file.type.split('/')[-1]
        return f"data:image/{file_ext};base64,{base64_str}"
    return None
```

**Explanation:**
- Converts an uploaded image file to a base64-encoded string with the correct data URI prefix.
- This format is required by the face swap API.

---

## 5. Making the Face Swap API Request

```python
def face_swap_request(swap_image_data, input_image_data):
    url = os.getenv("FACE_SWAP_API_URL", "http://localhost:5000/predictions")
    headers = {"Content-Type": "application/json"}
    payload = {
        "input": {
            "swap_image": swap_image_data,
            "input_image": input_image_data
        }
    }
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=30)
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
```

**Explanation:**
- Sends a POST request to the face swap API with the swap and input images as base64 strings.
- Handles errors gracefully and displays messages in the app if something goes wrong.
- Uses an environment variable for the API URL, with a default for local development.

---

## 6. Performing the Batch Face Swap

```python
if st.button("Perform Batch Face Swap"):
    if swap_image is None or not input_images:
        st.error("Please upload both swap image and at least one input image!")
    else:
        swap_image_data = encode_image_to_base64(swap_image)
        progress_bar = st.progress(0)
        status_text = st.empty()
        results_container = st.container()
        with results_container:
            st.subheader("Results")
            num_cols = min(3, len(input_images))
            results_cols = st.columns(num_cols)
            for idx, input_image in enumerate(input_images):
                progress = (idx + 1) / len(input_images)
                progress_bar.progress(progress)
                status_text.text(f"Processing image {idx + 1} of {len(input_images)}...")
                input_image_data = encode_image_to_base64(input_image)
                result = face_swap_request(swap_image_data, input_image_data)
                if result and result.get("status") == "succeeded" and result.get("output"):
                    try:
                        img_data = result["output"]
                        if "," in img_data:
                            img_data = img_data.split(",")[1]
                        img_bytes = base64.b64decode(img_data)
                        result_image = Image.open(io.BytesIO(img_bytes))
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
            progress_bar.progress(1.0)
            status_text.text("Processing complete!")
```

**Explanation:**
- When the user clicks the button, checks that both swap and input images are uploaded.
- Encodes the swap image once, then processes each input image in a loop:
    - Updates a progress bar and status text.
    - Encodes the input image and sends it to the API.
    - If successful, decodes the result and displays it in a grid.
    - Handles errors for each image individually.
- Shows all results in a responsive layout.

---

## 7. Wrapping Up

With this app, users can upload a face to swap and batch process multiple target images. The results are displayed in a user-friendly grid, and errors are handled gracefully.

You can further extend this app by:
- Adding download buttons for results
- Supporting more image formats
- Deploying the API and Streamlit app to the cloud

Happy coding! 
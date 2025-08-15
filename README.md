# Face Swap Application

A web-based face swap application built with Streamlit that supports both batch image processing and video face swapping.

## Features

- **Dual Mode Operation**: 
  - **Image Mode**: Batch process multiple images with face swapping
  - **Video Mode**: Process videos with face swapping
- **Web Interface**: User-friendly Streamlit web application with mode selection
- **Real-time Progress**: Progress tracking and status updates during processing
- **File Preview**: Preview uploaded images and videos before processing
- **Download Support**: Download processed videos directly from the interface
- **Error Handling**: Comprehensive error handling with user-friendly messages
- **Docker Support**: Fully containerized with Docker Compose for easy deployment

## Prerequisites

- Docker and Docker Compose installed on your system
- At least 4GB of available RAM for the face-swap model
- **For Video Face Swapping**: NVIDIA GPU with TensorRT support (CUDA-compatible)
  - The video face swap model requires GPU acceleration
  - Image face swapping works on CPU-only systems

## Quick Start

1. Clone this repository:
   ```bash
   git clone <repository-url>
   cd face-swap
   ```

2. Start the application using Docker Compose:
   ```bash
   docker-compose up --build
   ```

3. Open your browser and navigate to:
   ```
   http://localhost:8501
   ```

4. Upload your images and start face swapping!

## Usage

### Image Face Swap Mode
1. **Select Mode**: Choose "Image Face Swap" from the dropdown
2. **Upload Swap Image**: Choose the source image containing the face you want to swap from
3. **Upload Target Images**: Select multiple images where you want the face to be swapped onto
4. **Process**: Click "Perform Batch Face Swap" to start the batch processing
5. **Results**: View the processed images with swapped faces in real-time

### Video Face Swap Mode
1. **Select Mode**: Choose "Video Face Swap" from the dropdown
2. **Upload Swap Image**: Choose the source image containing the face you want to swap from
3. **Upload Target Video**: Select a video file (MP4, AVI, MOV, MKV)
4. **Process**: Click "Perform Video Face Swap" to start processing
5. **Download**: Download the processed video with face swapping applied

**Note**: Video processing may take several minutes depending on video length and system specifications.

## Architecture

The application consists of two main components:

### Streamlit Frontend (`streamlit-app`)
- Built on Python 3.9-slim
- Handles file uploads and user interface
- Processes images in batches with progress tracking
- Communicates with the face-swap model via HTTP API

### Face-Swap Model (`face-swap-model`)
- Pre-built face-swap model from Replicate
- Runs on port 5000 internally
- Processes face-swap requests via REST API

## Dependencies

- **streamlit==1.28.0**: Web application framework
- **requests==2.31.0**: HTTP client for API communication
- **Pillow==10.0.0**: Image processing library

## Environment Variables

- `FACE_SWAP_API_URL`: URL for the face-swap model API (default: `http://face-swap-model:5000/predictions`)

## Development

To run locally without Docker:

1. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Ensure the face-swap model service is running on `localhost:5000`

3. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```

## Supported File Formats

### Images
- JPEG (.jpg, .jpeg)
- PNG (.png)

### Videos
- MP4 (.mp4)
- AVI (.avi)
- MOV (.mov)
- MKV (.mkv)

## Troubleshooting

### General Issues
- **Connection errors**: Ensure both containers are running and can communicate
- **Port conflicts**: If port 5001 is in use, modify the port mapping in `docker-compose.yml`
- **Memory issues**: Ensure adequate system memory is available for the face-swap model

### Video Face Swap Issues  
- **"SETUP_FAILED" error**: The video model requires NVIDIA GPU with TensorRT support
  - Check if you have an NVIDIA GPU installed
  - Ensure NVIDIA Docker runtime is properly configured
  - Consider using image mode instead if GPU is not available
- **Long processing times**: Video processing is computationally intensive
  - Reduce video resolution or length for faster processing
  - Ensure sufficient GPU memory is available

### Image Face Swap Issues
- **Timeout issues**: Large images may take longer to process; consider reducing image size
- **Processing failures**: Ensure faces are clearly visible in the uploaded images

## License

[Add your license information here] 
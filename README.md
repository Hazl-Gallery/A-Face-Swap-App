# Face Swap Application

A web-based batch face swap application built with Streamlit that allows users to swap faces from one image onto multiple target images simultaneously.

## Features

- **Batch Processing**: Upload one source face and multiple target images for simultaneous processing
- **Web Interface**: User-friendly Streamlit web application
- **Real-time Progress**: Progress tracking and status updates during batch processing
- **Image Preview**: Preview uploaded images and processed results
- **Error Handling**: Comprehensive error handling for API failures and image processing issues
- **Docker Support**: Fully containerized with Docker Compose for easy deployment

## Prerequisites

- Docker and Docker Compose installed on your system
- At least 4GB of available RAM for the face-swap model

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

1. **Upload Swap Image**: Choose the source image containing the face you want to swap from
2. **Upload Target Images**: Select multiple images where you want the face to be swapped onto
3. **Process**: Click "Perform Batch Face Swap" to start the batch processing
4. **Results**: View the processed images with swapped faces in real-time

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

## Supported Image Formats

- JPEG (.jpg, .jpeg)
- PNG (.png)

## Troubleshooting

- **Connection errors**: Ensure both containers are running and can communicate
- **Timeout issues**: Large images may take longer to process; consider reducing image size
- **Memory issues**: Ensure adequate system memory is available for the face-swap model

## License

[Add your license information here] 
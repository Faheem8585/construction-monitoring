# Construction Site Monitoring

This project implements an automated monitoring system for construction sites using computer vision. It utilizes the YOLOv8 object detection model to identify and track various elements in construction footage, such as workers, machinery, and safety equipment.

## Features

- **Object Detection**: Detects common construction site objects (workers, excavators, trucks, etc.)
- **Video Processing**: Processes input video files and generates annotated output videos.
- **Easy to Use**: Simple command-line interface for processing videos.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd construction-monitoring
    ```

2.  **Create a virtual environment (optional but recommended):**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
    *Note: If `requirements.txt` is missing, you can install the necessary packages directly:*
    ```bash
    pip install ultralytics opencv-python
    ```

## Usage

To process a video file, use the `monitor.py` script:

```bash
python monitor.py --source path/to/your/video.mp4 --output path/to/output.mp4
```

### Arguments

- `--source`: Path to the input video file (required).
- `--output`: Path to save the annotated output video (default: `output.mp4`).

## Example

```bash
python monitor.py --source site_footage.mp4 --output processed_footage.mp4
```

## Model

The project currently uses the `yolov8n` (nano) model for a balance of speed and accuracy. You can easily switch to larger models (s, m, l, x) in the code if higher accuracy is required.

## License

This project is open source and available under the [MIT License](LICENSE).

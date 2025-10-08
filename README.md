
# Bedvibes - Audio Control Web Application

This is a simple Flask web application designed to control audio output on a Raspberry Pi. It features a professional and centered UI for a better user experience.

## Features

- Web-based UI with controls for playback (play, pause, stop) and volume.
- Tabbed interface for different settings ('bedvibes', 'sound', 'settings').
- Dynamic album cover that can be updated from a backend endpoint (now with a default image).
- Vertical graphical equalizer UI with dB labels.
- Customizable background image.
- Placeholder for network settings.

## Setup

1.  **Prerequisites:**
    - Python 3
    - `python3-venv` package (on Debian/Ubuntu)

2.  **Installation:**
    - Clone the repository (or download the files).
    - Create a virtual environment: `python3 -m venv venv`
    - Install dependencies: `venv/bin/pip install Flask`

## Running the Application

1.  **Start the server:**
    ```bash
    ./venv/bin/python app.py
    ```

2.  **Access the application:**
    Open your web browser and navigate to `http://<your-raspberry-pi-ip>:5000` (or `http://127.0.0.1:5000` if running locally).


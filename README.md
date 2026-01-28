# Smart Car Control Interface

Web-based control interface for a smart car platform, built using Flask.
The application allows remote control of the car movement and camera servos
through a browser-based UI.

## Features
- Real-time car movement control (forward, backward, left, right, stop)
- Camera pan/tilt control using servo motors
- Keyboard controls (W/A/S/D, Arrow keys, I/J/K/L)
- Web UI served via Flask
- Hardware abstraction for cross-platform development

## Tech Stack
- Python
- Flask
- HTML / CSS / JavaScript
- I2C communication (Raspberry Pi)

## Project Structure
smart car/
├─ app.py
├─ car.py
├─ index.html
└─ static/
   ├─ style.css
   └─ controls.js

   
## Notes
This project was developed and tested on a physical smart car platform.
For public release, hardware-specific dependencies are abstracted so the
web interface can run without connected hardware.

## How to Run
```bash
pip install flask
python app.py
Then open: http://localhost:5000/robot

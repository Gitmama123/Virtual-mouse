# 🖱️ System-Level Virtual Mouse

Control your computer's mouse using hand gestures detected through your webcam!

## ⚡ Quick Start (Automated Setup)

> **Note:** This project requires **Python 3.12** due to MediaPipe compatibility.

### Option 1: Automated Setup (Recommended)

1. **Run the setup script** (creates Python 3.12 environment):
   ```bash
   setup.bat
   ```

2. **Run the virtual mouse:**
   ```bash
   run.bat
   ```

That's it! The scripts handle everything automatically.

### Option 2: Manual Setup

If you prefer manual setup, see the [Manual Installation](#manual-installation) section below.

## 🧠 Architecture

```
Webcam → OpenCV → Hand Detection → Landmark Extraction → Gesture Logic → PyAutoGUI → OS Cursor
```

## 📦 Manual Installation

> **Important:** You need Python 3.12 (not 3.14) for MediaPipe compatibility.

1. **Create Python 3.12 virtual environment:**
   ```bash
   py -3.12 -m venv venv_mouse
   venv_mouse\Scripts\activate
   ```

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python virtual_mouse.py
   ```

## 🎮 Gesture Controls

| Gesture | Action |
|---------|--------|
| **Index finger up** | Move mouse cursor |
| **Thumb + Index pinch** | Left click |
| **Index + Middle close** | Right click |
| **Fist** | Drag (hold) |
| **Press `q`** | Exit program |

## 🚀 Usage

1. **Run the program:**
   ```bash
   python virtual_mouse.py
   ```

2. **Position yourself:**
   - Sit in front of your webcam
   - Ensure good lighting
   - Keep your hand visible in the camera frame

3. **Start controlling:**
   - Point with your index finger to move the cursor
   - Make gestures to click, right-click, or drag

4. **Exit:**
   - Press `q` key to quit

## 🛡️ Safety Tips

- **Failsafe:** Move your mouse to the **top-left corner** to trigger PyAutoGUI's failsafe if things go wild (if enabled)
- **Quick exit:** Press `q` anytime to exit the program
- **Testing:** Don't run in fullscreen initially - test in windowed mode first
- **Camera access:** Make sure your webcam isn't being used by another application

## 🔧 Troubleshooting

**Camera not detected:**
- Check if another app is using the webcam
- Try changing `cv2.VideoCapture(0)` to `cv2.VideoCapture(1)` if you have multiple cameras

**Gestures not responding:**
- Ensure good lighting
- Keep your hand clearly visible
- Adjust `min_detection_confidence` in the code (default: 0.7)

**Mouse movements too sensitive:**
- Adjust the distance thresholds (default: 30) for click/right-click detection
- Add smoothing to mouse movements if needed

## 📝 Notes

- This uses **system-level** mouse control via PyAutoGUI
- Works on Windows, macOS, and Linux
- Requires a working webcam
- Hand detection is powered by Google's MediaPipe

## ⚠️ Disclaimer

Use responsibly! This tool controls your actual system mouse. Make sure you understand the gestures before running in critical environments.

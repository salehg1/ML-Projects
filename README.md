# ML Projects

A collection of Python-based machine learning and computer vision mini-projects.

---

## Hand Gesture Recognition (`Hand_gesture.py`)

A real-time hand gesture recognition system using your webcam. Built with MediaPipe and OpenCV, it detects hand landmarks and classifies gestures live.

**Detected Gestures:**
- Thumbs Up
- Fist
- Palm Open
- Individual finger combinations

**Interactive Feature:**
Hold a **Fist** gesture for 2 seconds to trigger a consent prompt ("Wanna go to YouTube?"), then hold a **Palm Open** for 2 seconds to confirm — opens a YouTube link automatically.

**Tech Stack:**
- Python
- OpenCV (`cv2`) — webcam capture and display
- MediaPipe — hand landmark detection
- `webbrowser` — browser automation

**How to Run:**
```bash
pip install opencv-python mediapipe
python Hand_gesture.py
```
Press `Q` to quit.

---

## Polar Rose Visualizer (`PolarRose.py`)

An interactive desktop app that draws polar rose curves in real time using adjustable N and D parameters.

**Features:**
- Live re-draw on slider change
- N and D value sliders (range 1–10)
- Uses the formula: `r = cos((n/d) * θ)`

**Tech Stack:**
- Python
- Tkinter — GUI and sliders
- Turtle — curve drawing
- `math` — polar coordinate calculations

**How to Run:**
```bash
python PolarRose.py
```

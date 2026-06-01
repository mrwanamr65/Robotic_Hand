# 🤖 Hand Gesture Controlled Robotic Hand

This project allows you to control 5 servo motors using hand gestures via a webcam. The project relies on computer vision techniques to track hand landmarks and map their movements into precise control signals for an Arduino board.

---

## 📷 Project Images

*(Add your project images here)*

![Hardware Setup](Screenshot 2026-06-02 022936.png)
*Description: Wiring and connections for the Arduino and servo motors.*

![Software in Action](Screenshot 2026-06-02 023038.png)
*Description: The program running, showing hand tracking and calibration.*

---

## 🛠️ Requirements (Hardware & Software)

### Hardware:
* Arduino Board (e.g., Uno, Mega).
* Webcam.
* 5 x Servo Motors.
* Jumper Wires.

### Software & Libraries:
* Python 3.x
* Arduino IDE (to upload the `StandardFirmata` sketch).
* Python Libraries used:
  * `opencv-python` (cv2)
  * `mediapipe`
  * `pyfirmata`

---

## 🚀 Installation and Setup

### 1. Arduino Preparation
For the Python script to communicate with the Arduino, you need to upload the `StandardFirmata` code:
1. Open the Arduino IDE.
2. Go to `File` > `Examples` > `Firmata` > `StandardFirmata`.
3. Connect your Arduino to your PC and upload the code.

### 2. Install Python Libraries
Open your terminal or command prompt and run the following command to install the required libraries:
```bash
pip install opencv-python mediapipe pyfirmata

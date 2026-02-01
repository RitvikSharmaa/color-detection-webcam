
# 🎨 Color Detection Using Webcam (OpenCV)

A real-time **color detection system** built using **Python and OpenCV**, which detects a specific color from a webcam feed and draws a bounding box around the detected object using **contour-based detection**.

This project demonstrates practical usage of **HSV color space**, **image masking**, and **contour analysis** in computer vision.

---

## 🚀 Features

* 📷 Real-time webcam capture
* 🎯 Color detection using **HSV color space**
* 📦 **Contour-based object detection**
* 🟩 Bounding box drawn around detected color
* 🧹 Noise reduction using image filtering
* ⚡ Runs in real time

---

## 🧠 How It Works (High-Level)

1. Capture video frames from the webcam
2. Convert frames from **BGR → HSV**
3. Create a **binary mask** for the target color
4. Apply noise reduction on the mask
5. Detect **contours** from the mask
6. Filter contours by area to remove noise
7. Draw a bounding rectangle around detected objects

---

## 🧩 Why HSV Instead of RGB?

HSV separates **color information (Hue)** from **lighting (Value)**, making color detection:

* More robust to lighting changes
* Easier to tune than RGB

---

## 📦 Why Contours?

Contours allow the system to:

* Group pixels into meaningful objects
* Detect object boundaries
* Calculate object size and location
* Draw accurate bounding boxes

Without contours, detection would be limited to pixel-level analysis only.

---

## 🗂️ Project Structure

```
color-detection-webcam/
│
├── src/
│   ├── main.py        # Webcam capture & contour-based detection
│   └── util.py        # HSV limit helper function
│
├── requirements.txt
├── README.md
└── assets/
    └── demo.png       # Optional screenshot
```

---

## 🛠️ Technologies Used

* Python
* OpenCV
* NumPy
* Pillow (PIL)

---

## 📥 Installation

Clone the repository:

```bash
git clone https://github.com/RitvikSharmaa/color-detection-webcam.git
cd color-detection-webcam
```

Create a virtual environment (optional but recommended):

```bash
python -m venv venv
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run

```bash
python src/main.py
```

* Press **`q`** to quit the application.

---

## 🎛️ Customization

You can:

* Change the target color in `main.py`
* Tune HSV ranges in `util.py`
* Adjust contour area threshold to filter noise

---

## 📌 Example Use Cases

* Object tracking
* Color-based sorting systems
* Line-following robots
* Basic computer vision learning projects

---

## 🧠 Learning Outcomes

* Practical understanding of HSV color space
* Real-time image processing with OpenCV
* Contour-based object detection
* Noise handling in computer vision pipelines

---

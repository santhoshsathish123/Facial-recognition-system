# Facial Recognition System 📸

A real-time facial detection and recognition system built using Python and OpenCV. This project was developed as part of my internship at **CODTECH IT SOLUTIONS**. It captures live video from a webcam, detects human faces, and matches them against a pre-configured database of authorized profiles.

---

## 🚀 Features
* **Real-time Detection:** High-speed face tracking using optimized OpenCV Haar Cascades.
* **Dynamic Database Loading:** Automatically loads and tracks multiple individuals based on image filenames.
* **Fail-Safe Processing:** Robust pathing and image-loading pipelines engineered to bypass modern Python dependency conflicts.
* **Visual UI Overlay:** Displays live bounding tracking boxes with dynamically updated identity tags (Green for recognized individuals, Red for Unknown).

---

## 🛠️ Tech Stack & Prerequisites

* **Language:** Python 3.10+ (Tested up to Python 3.14)
* **Core Libraries:** * `opencv-python` (Computer Vision engine)
  * `numpy` (Matrix operations)

---

## 📂 Project Structure

Ensure your project files are organized exactly like this:

```text
Facial Recognition system/
│
├── known_faces/          # Store authorized target images here
│   ├── santhosh.jpg      # Example profile image
│   └── friend_name.png   # Additional profile image
│
├── main.py               # Main application source code
└── README.md             # Project documentation
Installation & Setup
Clone the Repository:
git clone [https://github.com/santhoshsathish123/Facial-Recognition-System.git](https://github.com/santhoshsathish123/Facial-Recognition-System.git)
cd "Facial Recognition system"
Install Required Libraries:
pip install opencv-python numpy
Configure Profiles:
Create a folder named known_faces if it doesn't exist.
Add a clear, close-up photo of yourself.
Name the image file exactly what you want your tag to be (e.g., santhosh.jpg)Controls:
q: Press the 'q' key on your keyboard while focusing on the webcam window to safely exit the system
Author
GitHub: @santhoshsathish123
Internship Provider: CODTECH IT SOLUTIONS
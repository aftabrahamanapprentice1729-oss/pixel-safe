# 🛡️ PixelSafe - Image Privacy & Enhancement Tool

> **Protect your privacy before sharing photos online. Remove and collect the hidden metadata (EXIF) and enhance image quality in one click.**

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Flask](https://img.shields.io/badge/Framework-Flask-green)
![License](https://img.shields.io/badge/License-MIT-orange)
![Status](https://img.shields.io/badge/Status-Live-success)

## 🌐 Live Demo
👉 **[Use PixelSafe Now](https://pixel-safe.onrender.com)**

---

## 🧐 Why This Exists?
Every photo you take with your phone contains hidden data called **EXIF metadata**. This often includes:
* 📍 **GPS Coordinates** (Exact location where the photo was taken)
* 📅 **Date & Time**
* 📱 **Device Model & Settings**

When you upload photos to social media or share them on messaging apps, this data can be extracted by strangers. **PixelSafe strips this data completely**, ensuring your location remains private.

### Key Features
* ✅ **Metadata Wiper:** Instantly removes GPS and camera data.
* ✅ **Zero-Knowledge Privacy:** Images are processed in memory and **never saved** to a database.
* ✅ **Smart De-Hazing:** Optional AI-based enhancement to fix blurry or foggy images while cleaning them.
* ✅ **Responsive Design:** Works on Desktop, Android, and iOS.

---

## 🛠️ Tech Stack
* **Backend:** Python (Flask)
* **Image Processing:** Pillow (PIL)
* **Frontend:** HTML5, CSS3 (Glassmorphism UI), JavaScript
* **Deployment:** Render (Gunicorn Server)

---

## 🚀 How to Run Locally
If you want to run this tool on your own computer for development:

1.  **Clone the repository**
    ```bash
    git clone [https://github.com/aftabrahamanapprentice1729-oss/pixel-safe.git](https://github.com/aftabrahamanapprentice1729-oss/pixel-safe.git)
    cd pixel-safe
    ```

2.  **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the application**
    ```bash
    python app.py
    ```

4.  **Open in Browser**
    Go to `http://127.0.0.1:5000`

---

## 📂 Project Structure
```text
pixel-safe/
│
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
├── Procfile            # Production server config (Gunicorn)
├── static/             # CSS, JS, and Images
└── templates/
    └── index.html      # Frontend UI
```
🤝 Contributing
Contributions are welcome! If you have ideas for new features (e.g., batch processing, dark mode), feel free to open an issue or submit a pull request.
Fork the Project
1. Create your Feature Branch (git checkout -b feature/AmazingFeature)
2. Commit your Changes (git commit -m 'Add some AmazingFeature')
3. Push to the Branch (git push origin feature/AmazingFeature)
4. Open a Pull Request

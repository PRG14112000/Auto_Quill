# 🧠 Meeting Summarizer (Django + Browser Extension)

[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.x-green.svg)](https://www.djangoproject.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)](#)
[![Made with ❤️ by Pratik](https://img.shields.io/badge/Made%20with-❤️%20by%20Pratik-red.svg)](#)

---

## 🧩 Overview

The **Meeting Summarizer** project automatically **records, transcribes, and summarizes** online meetings (Teams, Zoom, Google Meet, etc.) using a custom-built browser extension.  

### 🎯 Key Highlights
- 🎧 Automatically record and transcribe meetings  
- 🧠 AI-based meeting summary generation  
- 🔐 Secure login system using Django authentication  
- 🗂️ Access past meetings and summaries anytime  
- 🌍 Future upgrade: **Whisper API** for multilingual transcription  

---

## 🛠️ Tech Stack

| Category | Technology |
|-----------|-------------|
| Backend Framework | 🐍 Django |
| Frontend | HTML, CSS, JS |
| Browser Support | Chrome / Edge (via Extension) |
| Database | SQLite / PostgreSQL |
| API (Future) | OpenAI Whisper |
| Deployment | Localhost or Cloud VM |

---

## ⚙️ Setup Instructions

> 💡 All setup steps are also available in the `setup.sh` file.

<details>
<summary>🧾 Step-by-Step Installation Guide (click to expand)</summary>

# 🚀 Getting Started

### 1️⃣ Clone the Repository
Clone the repository by specifying the branch name:
```sh
https://github.com/pratikgupta142000/Auto_Quill.git
```

### 2️⃣ Create a Virtual Environment
🪟 For Windows:
```sh
python -m venv virtualenvironment
virtualenvironment\Scripts\activate
```
🐧 For macOS/Linux:
```sh
python3 -m venv virtualenvironment
source virtualenvironment/bin/activate
```

### 3️⃣ Install Required Packages
```sh
pip install -r requirements.txt
```

### 4️⃣ Set Your Django Secret Key
🪟 For Windows (PowerShell):
```sh
$env:SECRET_KEY="<your-secret-key>"
```
🐧 For macOS/Linux (bash/zsh):
```sh
export SECRET_KEY="<your-secret-key>"
```
🧩 To generate your own key:
```sh
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

### 5️⃣ Run Database Migrations
```sh
python manage.py migrate
```

### 6️⃣ Create a Superuser
```sh
python manage.py createsuperuser
```
Follow the prompts to set your username, email, and password.
Once created, you can log in using these credentials.

### 7️⃣ Start the Development Server
```sh
python manage.py runserver
```
Visit 👉 http://127.0.0.1:8000

</details>

# 🧠 Usage Flow
1. Install and enable the browser extension.
2. Join any meeting (Teams, Zoom, Meet, etc.).
3. Click the extension icon — it will automatically record and transcribe the session.
4. Log in to the Django web app to view:
    🗒️ Full transcript
    ✍️ AI-generated summary
5. Summaries remain available for future reference.

# 🔐 Credentials Management
You only need to create the superuser once — data persists across server restarts.
Keep your Secret Key private using environment variables (do not push it to GitHub).
You can check registered users from the Django Admin panel:
Visit http://127.0.0.1:8000/admin
Log in using your superuser credentials.

# 🖼️ Screenshots

## 🔒 Login Page


![alt text](image.png)




## 🧾 Meeting Summary Page

![alt text](image-1.png)



![alt text](image-2.png)



![alt text](image-3.png)



![alt text](image-4.png)



![alt text](image-5.png)



![alt text](image-6.png)

# 🌐 Browser Extension Setup
<details>
<summary>Click to view instructions</summary>

1. Open your browser’s **Extensions page**.  
2. Turn on **Developer Mode**.  
3. Click **“Load Unpacked”** and select your **extension folder**.  
4. During meetings, simply click the **extension icon** — it automatically handles recording, transcription, and syncing.  

</details>

# 🧰 Helpful Commands
| Purpose                     | Command                                  |
| --------------------------- | ---------------------------------------- |
| Activate venv (Windows)     | `virtualenvironment\Scripts\activate`    |
| Activate venv (macOS/Linux) | `source virtualenvironment/bin/activate` |
| Run Server                  | `python manage.py runserver`             |
| Run Migrations              | `python manage.py migrate`               |
| Create Superuser            | `python manage.py createsuperuser`       |

# 📜 License
This project is licensed under the MIT License — feel free to use, modify, and distribute.

⭐ If you find this project helpful, don’t forget to star the repo on GitHub!

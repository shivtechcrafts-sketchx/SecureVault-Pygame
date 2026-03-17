<div align="center">

# 🔐 SecureVault Pygame
### 🚀 Futuristic Animated Desktop Security Vault built with Python + Pygame

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/Pygame-UI%20Engine-green?style=for-the-badge&logo=pygame" />
  <img src="https://img.shields.io/badge/Status-Active%20Development-cyan?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Style-Futuristic%20Cyber%20UI-8A2BE2?style=for-the-badge" />
</p>

<p align="center">
  <img src="https://readme-typing-svg.herokuapp.com?font=Orbitron&size=24&duration=3000&pause=1000&color=00D9FF&center=true&vCenter=true&width=700&lines=Futuristic+Animated+Login+System;Cyberpunk+Desktop+Vault+Manager;Secure+Notes+%2B+Authentication+System;Built+with+Python+%2B+Pygame" alt="Typing SVG" />
</p>

---

## 🌌 Project Preview

> **SecureVault Pygame** is a futuristic animated desktop application built with **Python** and **Pygame**.  
> It combines a **modern login/register system** with a **secure local vault manager** where users can store private notes or credentials in a clean cyber-style UI.

✨ This is **not just a login screen** — it is a **mini desktop product** with:
- authentication
- local user storage
- secure vault entries
- animated backgrounds
- glowing UI elements
- multi-screen navigation
- modular project architecture

---


# ✨ Features

## 🔐 Authentication System
- User Registration
- User Login
- Password Masking
- Failed Attempt Handling
- Account Lock Logic (if enabled in auth system)
- Session-based navigation

## 🗂 Secure Vault System
- Add vault entries
- Store title + content
- Search saved notes
- Delete notes
- User-specific vault storage
- Local JSON persistence

## 🎨 Futuristic Animated UI
- Animated starfield background
- Floating glow orbs
- Cyber HUD corners
- Live pulse rings
- Glassmorphism panels
- Neon buttons
- Cursor + glowing input fields
- Real-time animated effects (Pygame native)

## 🏗 Clean Project Architecture
- Multi-file modular structure
- Separate UI / Core / Screens logic
- Reusable components
- Easy to scale into bigger desktop app

---

# 🧠 What This Project Actually Demonstrates

This project is designed to show practical skills in:

- **Python application development**
- **Pygame UI engineering**
- **Authentication logic**
- **JSON file handling**
- **CRUD operations**
- **Screen/state management**
- **Reusable component design**
- **Animated UI systems**
- **Desktop product architecture**

If you're building a portfolio, this project is much stronger than a basic “login page demo”.

---

# 🛠 Tech Stack

```bash
Python
Pygame
JSON (Local Storage)
Custom Animated UI Engine
Modular OOP Structure
```

---

# 📁 Project Structure

```bash
SecureVault-Pygame/
│
├── main.py
├── requirements.txt
├── README.md
│
├── assets/
│   ├── icon.png
│   ├── logo.png
│   ├── preview.gif            # add your demo gif here
│   └── screenshot.png         # optional screenshot
│
├── data/
│   ├── users.json
│   └── vault_data.json
│
├── core/
│   ├── config.py
│   ├── storage.py
│   ├── auth.py
│   ├── utils.py
│   ├── particles.py
│   └── animated_assets.py
│
├── ui/
│   ├── components.py
│   ├── login_screen.py
│   ├── register_screen.py
│   ├── dashboard_screen.py
│   └── vault_screen.py
│
└── screens/
    ├── screen_manager.py
    └── states.py
```

---

# 🚀 Installation

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/SecureVault-Pygame.git
cd SecureVault-Pygame
```

## 2️⃣ Create Virtual Environment (Recommended)

### Windows
```bash
python -m venv venv
venv\Scripts\activate
```

### Mac / Linux
```bash
python3 -m venv venv
source venv/bin/activate
```

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run the Project

```bash
python main.py
```

---

# 📦 Requirements

```txt
pygame
pillow
```

> `pillow` is optional if you use generated static assets / icons / logos.  
> Main animated UI works primarily in **Pygame**.

---

# 🖼 Recommended Screenshot / GIF Setup

To make this repository look **actually premium**, add:

- `assets/preview.gif` → short screen recording of login → register → vault
- `assets/screenshot.png` → best single screenshot of login screen

### Best workflow:
1. Run project
2. Record 5–8 sec clip
3. Convert to GIF
4. Save as:
```bash
assets/preview.gif
```

---

# 🔥 Core Modules Explained

## `core/auth.py`
Handles:
- user registration
- login validation
- password checking
- failed attempts
- account lock behavior

## `core/storage.py`
Handles:
- reading JSON files
- writing JSON files
- saving users
- saving vault data

## `core/animated_assets.py`
Handles:
- animated starfield
- glow orbs
- cyber grid
- scanlines
- pulse rings
- HUD corner effects
- live glass panels

## `ui/components.py`
Reusable UI components:
- animated buttons
- input fields
- labels
- glow effects

## `screens/screen_manager.py`
Controls:
- screen switching
- app flow
- current active state

---

# 🧪 Example Use Case

### User Flow:
```text
Launch App
   ↓
Login Screen
   ├── Register New Account
   └── Login Existing User
         ↓
     Dashboard
         ↓
     Open Vault
         ├── Add secure notes
         ├── Search entries
         └── Delete entries
```

---

# 💡 Why This Project Is Strong

A lot of beginner Python projects are:
- calculator
- to-do list
- static login form
- simple CRUD in one file

This project is stronger because it combines:

- UI design
- desktop interaction
- animation
- file persistence
- multi-screen flow
- authentication
- modular architecture

That makes it much better for:
- **GitHub portfolio**
- **internship showcase**
- **college mini-project**
- **Python + Pygame resume projects**

---

# 📌 Current Status

### ✅ Implemented
- Login Screen
- Register Screen
- Dashboard Screen
- Vault Screen
- Add Notes
- Search Notes
- Delete Notes
- JSON Storage
- Animated Cyber UI
- Multi-screen architecture

### 🚧 Planned / Optional Upgrades
- Show/Hide Password
- Edit Note
- Scrollable Vault List
- Confirm Delete Popup
- Loading Splash Screen
- Screen Fade Transitions
- Password Hashing
- Better user validation
- Export / Backup vault data

---

# 🔒 Security Note

This project is a **local educational desktop project**.

Current version may store:
- users
- passwords
- vault data

inside local **JSON files** for simplicity.

⚠️ For production-grade security, future upgrades should include:
- password hashing (`bcrypt`)
- encrypted storage
- secure file handling
- password reset / unlock flow

---

# 🌟 Future Scope

Possible future upgrades:
- AES encrypted vault storage
- Theme switching (blue / red / green neon themes)
- Fingerprint-style loading animation
- Voice-controlled commands
- Iron Man / JARVIS style HUD
- Export vault to encrypted file
- SQLite instead of JSON
- Better access control
- Admin mode
- Dark / Light cyber themes

---

# 🧑‍💻 Author

**Shiv**

> Built as a futuristic Python desktop project focused on authentication, animated UI, and local secure vault management.

---

# 📜 License

This project is open-source and available under the **MIT License**.

---

# ⭐ Support

If you like this project:

- ⭐ Star this repo
- 🍴 Fork it
- 🛠 Improve it
- 📢 Share it

---

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:001F3F,100:00D9FF&height=120&section=footer"/>
</p>

</div>

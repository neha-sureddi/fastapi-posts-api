# fastapi-posts-api

A modern backend API built with **FastAPI** for posting, uploading images/videos, and managing user feeds with authentication.

This project features user authentication (JWT), file uploads (ImageKit), and a social-style posts feed.

---

## 🚀 Features

✨ **User Authentication**
- Register / Login
- JWT auth with secure token-based sessions  
- Password reset & email verification support

📤 **File Uploads**
- Upload images & videos via API
- Stored using **ImageKit**
- Auto unique file naming + tagging support

📃 **Posts Feed**
- Create posts with captions
- List feed (sorted by newest first)
- Show owner status + user email
- Delete your own posts safely

🐍 **Async Support**
- Uses SQLAlchemy Async & async session dependency
- Fast and scalable

---

## 📦 Tech Stack

| Layer | Technology |
|-------|------------|
| Web Framework | FastAPI |
| Auth | FastAPI Users |
| DB | SQLAlchemy Async |
| File Storage | ImageKit |
| Python Version | >= 3.10 |
| API Docs | Swagger / Redoc |

---

## 🛠️ Getting Started

### 1. Clone the repo

```bash
git clone https://github.com/neha-sureddi/fastapi-posts-api.git
cd fastapi-posts-api

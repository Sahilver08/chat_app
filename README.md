# Full Stack Chat Application – Phase 2

## 📌 Project Overview

This project is a **full-stack chat application** developed as part of the **Full Stack Developer – Phase 2 assignment**.  
It demonstrates backend API development using **Django REST Framework** and frontend integration using **React**.

The application allows users to send messages, receive rule-based responses from a bot, and persist conversations even after refreshing the page.

The project is intentionally designed to be **simple, explainable, and extendable**, following real-world development practices.

---

## 🎯 Assignment Objectives Covered

- Backend development using Django
- REST API creation using Django REST Framework
- Rule-based chatbot logic (no external AI APIs)
- Database persistence
- Frontend–backend integration using React
- Clean project structure
- Proper documentation and explainability

---

## 🛠️ Tech Stack

### Backend

- Python
- Django
- Django REST Framework
- SQLite (default Django database)
- django-cors-headers

### Frontend

- React (Vite)
- JavaScript
- HTML
- CSS (plain CSS, no UI frameworks)

---

## 📂 Project Structure

### Root Structure

CHAT_APP/
├── backend/
├── chat-frontend/
├── venv/
└── README.md

---

### Backend Structure (`backend/`)

backend/
├── backend/
│ ├── settings.py
│ ├── urls.py
│ └── ...
├── chat/
│ ├── models.py # Conversation and Message models
│ ├── admin.py # Admin configuration
│ ├── serializers.py # DRF serializers
│ ├── services.py # Core rule-based chat logic
│ ├── views.py # API views
│ ├── urls.py # Chat API routes
│ └── ...
├── users/ # (Future scope – authentication & user management)
│ ├── models.py
│ ├── views.py
│ ├── urls.py
│ └── ...
├── manage.py
└── db.sqlite3

---

### Frontend Structure (`chat-frontend/`)

chat-frontend/
├── src/
│ ├── components/
│ │ ├── ChatWindow.jsx
│ │ ├── MessageList.jsx
│ │ └── MessageInput.jsx
│ ├── services/
│ │ └── api.js # Backend API communication
│ ├── App.jsx
│ ├── App.css
│ └── main.jsx
├── package.json
└── vite.config.js

---

## ⚙️ Backend Design

### Models

- **User**

  - Django built-in User model
  - Used for ownership of conversations

- **Conversation**

  - Linked to a user
  - Represents a chat session

- **Message**
  - Linked to a conversation
  - Stores sender (`user` or `bot`)
  - Stores content and timestamp

---

### Core Chat Logic

Chat responses are generated using a **rule-based engine** implemented in `services.py`.

Characteristics:

- No external AI APIs
- Deterministic and explainable logic
- Easy to extend with additional rules

Example logic:

- Greetings → greeting response
- Help queries → guidance response
- Unknown input → fallback response

This approach was chosen to keep the system transparent and aligned with assignment requirements.

---

## 🔌 REST APIs

### 1️⃣ Send Message API

POST /api/chat/send/

css
Copy code

**Request Body**

```json
{
  "user_id": 1,
  "message": "hello",
  "conversation_id": 1
}


Functionality

Saves the user message

Generates a bot response using rule-based logic

Saves the bot message

Returns full conversation data


2️⃣ Chat History API

GET /api/chat/history/<conversation_id>/


Functionality

Returns all messages for a conversation

Used to restore chat history after page refresh


🎨 Frontend Design

Built using React functional components

Clean separation between UI components and API logic

Plain CSS used for basic styling

No authentication implemented (intentional design decision)


🔄 Session Persistence Strategy

Conversation ID is stored in localStorage

On page refresh:

Conversation ID is restored

Chat history is fetched from the backend

Ensures chat continuity without authentication


▶️ How to Run the Project

Backend Setup

cd backend
venv\Scripts\activate
python manage.py runserver

Backend runs at:

http://127.0.0.1:8000/


Frontend Setup

cd chat-frontend
npm install
npm run dev

Frontend runs at:

http://localhost:5173/


👤 Author

Sahil Verma
Full Stack Developer

Tech Stack: Python, Django, Django REST Framework, React
Project Type: Academic / Assignment (Phase 2)

Email: sahilver21430@gmail.com

GitHub: https://github.com/Sahilver08

LinkedIn: https://linkedin.com/in/sahil-verma-70b8a0238~
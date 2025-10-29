# 🕒 Remind-me-later

A simple and elegant Django REST API that lets users create reminders via **Email** or **SMS**.  
The project focuses on doing one thing and doing it well — allowing users to schedule reminders with a message, date, and time.

---

## 🚀 Features

✅ Create reminders with:
- 📅 Date  
- ⏰ Time  
- 💬 Message  
- ✉️ Reminder Type (Email or SMS)

✅ Built with Django REST Framework  
✅ Designed for easy extension (e.g., Push, WhatsApp, Slack reminders in the future)

---

## 🧠 Tech Stack

- **Backend:** Django, Django REST Framework  
- **Database:** SQLite (can easily switch to PostgreSQL/MySQL)  
- **Language:** Python  
- **API Testing:** Postman / cURL  

---

## 🧩 API Endpoint

### **POST** `/api/reminders/create/`

#### 📥 Request Body (JSON)
```json
{
  "message": "Meeting with Tony Stark",
  "date": "2025-10-30",
  "time": "09:30:00",
  "reminder_type": "email"
}
```

#### 📥 Response (JSON)
```json
{
  "id": 1,
  "message": "Meeting with Tony Stark",
  "date": "2025-10-30",
  "time": "09:30:00",
  "reminder_type": "email",
  "created_at": "2025-10-29T18:30:00Z"
}

```

## ⚙️ Setup & Installation

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/<your-username>/Remind-me-later.git
cd Remind-me-later
```

### 2️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 3️⃣ Apply Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4️⃣ Run the Development Server
```bash
python manage.py runserver
```

You can now send **POST** requests to this endpoint using Postman or cURL.

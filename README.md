# ResolveAI – Automated Customer Resolution Agent

> An AI-powered customer support platform built with Flask, featuring intelligent ticket routing, sentiment analysis, real-time chat, and a full admin analytics dashboard.

---

## 🚀 Features

- **AI Sentiment Analysis** – Automatically detects negative sentiment and escalates tickets to high priority
- **Smart Chatbot** – Context-aware floating AI assistant that handles common queries
- **Customer Portal** – Submit tickets, track status, and reply to conversations
- **Admin Dashboard** – Real-time analytics with charts, ticket management, and inline status updates
- **Knowledge Base** – Searchable self-service articles with category filters and helpful-vote system
- **User Profiles** – Personal info, notification preferences, and theme settings
- **n8n Webhook Integration** – Ready-made endpoint for workflow automation
- **Glassmorphism UI** – Premium dark-mode design with micro-animations

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3, Flask 3.x |
| Database | SQLite + SQLAlchemy ORM |
| Auth | Flask-Login + Werkzeug password hashing |
| Frontend | Tailwind CSS (CDN), Vanilla JS, Chart.js |
| Icons | Font Awesome 6 |
| Fonts | Inter + Outfit (Google Fonts) |

---

## ⚙️ Setup & Run

### 1. Clone the repository
```bash
git clone https://github.com/Barath-alpha/AI-Powered-Automated-Customer-Resolution-.git
cd AI-Powered-Automated-Customer-Resolution-
```

### 2. Create a virtual environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Seed the database with demo data
```bash
python seed.py
```

This creates:
- **Admin account:** `admin@resolveai.com` / `admin123`
- **Customer account:** `customer@example.com` / `password123`
- Sample tickets, messages, and 6 Knowledge Base articles

### 5. Run the application
```bash
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

---

## 📁 Project Structure

```
ResolveAI/
├── app.py                  # Flask application factory
├── config.py               # Configuration (secret key, DB URI, upload folder)
├── models.py               # SQLAlchemy models (User, Ticket, Message, etc.)
├── seed.py                 # Database seeding script
├── clear_db.py             # Utility to reset the database
├── requirements.txt        # Python dependencies
│
├── routes/
│   ├── auth.py             # Login, register, logout
│   ├── customer.py         # Customer dashboard, ticket submit & reply
│   ├── admin.py            # Admin dashboard, ticket management & replies
│   ├── api.py              # AI chat API, KB helpful-vote endpoint
│   ├── kb.py               # Knowledge Base index & article view
│   ├── profile.py          # User profile & preferences
│   ├── tickets.py          # Agent ticket management list
│   └── main.py             # Homepage, About, Contact
│
├── templates/
│   ├── base.html           # Base layout with nav, chatbot, footer
│   ├── index.html          # Landing page
│   ├── auth/               # Login & Register pages
│   ├── customer/           # Dashboard, new ticket, view ticket
│   ├── admin/              # Admin dashboard, ticket management & detail
│   ├── kb/                 # Knowledge base index & article pages
│   └── profile/            # User profile page
│
└── static/
    ├── css/style.css       # Premium glassmorphism styles
    ├── js/main.js          # Chatbot, profile dropdown, animations
    └── uploads/            # User file uploads (gitignored)
```

---

## 🔑 Demo Credentials

| Role | Email | Password |
|---|---|---|
| Admin | admin@resolveai.com | admin123 |
| Customer | customer@example.com | password123 |

---

## 📸 Key Pages

| Page | URL |
|---|---|
| Landing Page | `/` |
| Customer Dashboard | `/customer/dashboard` |
| Submit Ticket | `/customer/ticket/new` |
| Admin Analytics | `/admin/dashboard` |
| Ticket Management | `/tickets/manage` |
| Knowledge Base | `/kb/` |
| Profile | `/profile/` |

---

## 🤖 AI Features (Mock)

The AI logic is implemented as rule-based NLP for the hackathon demo:

- **Sentiment Detection** — keywords like "frustrated", "angry" → Negative → High Priority auto-escalation
- **Chat Intent Matching** — 8 intent patterns (payment, password, refund, invoice, performance, cancel, agent request)
- **Auto AI Replies** — contextual AI responses when customers reply with keywords like "thanks", "urgent", "refund"

---

## 📄 License

MIT License — free to use, modify, and distribute.

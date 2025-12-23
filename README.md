# 🍔 Crisp Nation Restaurant Management System

A modern, full-stack restaurant management application built with FastAPI and vanilla JavaScript. Features a stunning UI with glassmorphism effects, real-time order tracking, and comprehensive admin dashboard.

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.9+-brightgreen.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)
![License](https://img.shields.io/badge/license-MIT-orange.svg)
![Code Style](https://img.shields.io/badge/code%20style-black-000000.svg)
![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)

---

## ✨ Features

### 🎨 Customer Interface
- **Premium Design** - Glassmorphism UI with warm gradient color scheme
- **Menu Browsing** - Beautiful card-based menu with images
- **Real-time Cart** - Live cart updates with smooth animations
- **Order Tracking** - Track order status by ID
- **Order History** - View past orders

### 📊 Admin Dashboard
- **Analytics** - Revenue trends, order status, top items
- **Live Charts** - Interactive Chart.js visualizations
- **Order Management** - Update order status in real-time
- **Menu CRUD** - Add, edit, delete menu items
- **KPI Cards** - Weekly revenue, active orders, top sellers

### 🔒 Security
- Session-based authentication
- Cookie-based admin access
- Password protection
- CORS configuration

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd resturant-app
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up environment variables**
```bash
cp .env.example .env
```
Edit `.env` and update:
- `SECRET_KEY` - Generate with: `python -c "import secrets; print(secrets.token_urlsafe(32))"`
- `ADMIN_USERNAME` - Your admin username
- `ADMIN_PASSWORD` - Your admin password

4. **Run the application**
```bash
uvicorn app.main:app --reload
```

5. **Access the app**
- **Customer UI**: http://localhost:8000
- **Admin Dashboard**: http://localhost:8000/dashboard
- **Login**: http://localhost:8000/login
- **API Docs**: http://localhost:8000/docs

---

## 📁 Project Structure

```
resturant-app/
├── .github/              # GitHub configuration
│   ├── ISSUE_TEMPLATE/   # Issue templates
│   ├── workflows/        # CI/CD workflows
│   └── pull_request_template.md
├── app/                  # Main application package
│   ├── api/              # API route handlers
│   │   ├── chat.py       # Chatbot endpoints
│   │   ├── dashboard.py  # Admin dashboard endpoints
│   │   ├── menu.py       # Menu management endpoints
│   │   ├── orders.py     # Order management endpoints
│   │   └── pages.py      # Page rendering endpoints
│   ├── core/             # Core configuration
│   │   └── config.py     # Application settings
│   ├── db/               # Database setup
│   │   └── __init__.py   # Database initialization
│   ├── models/           # SQLAlchemy ORM models
│   ├── schemas/          # Pydantic validation schemas
│   ├── services/         # Business logic layer
│   │   ├── chatbot.py    # Chatbot service
│   │   ├── knowledge_base.py
│   │   └── order_service.py
│   ├── utils/            # Utility functions
│   └── main.py           # FastAPI application entry
├── api/                  # Vercel serverless functions
│   └── index.py          # Vercel entry point
├── data/                 # Data files
│   ├── menu.json         # Menu data
│   ├── restaurant_knowledge_base.json
│   └── restaurant_v2.db  # SQLite database
├── debug/                # Development/debug scripts
├── docs/                 # Documentation
│   ├── CHATBOT_GUIDE.md
│   ├── DEPLOYMENT.md
│   └── README.md
├── scripts/              # Utility scripts
│   ├── add_ingredients.py
│   ├── force_init_db.py
│   └── test_chatbot.py
├── static/               # Static assets
│   ├── css/              # Stylesheets
│   ├── js/               # JavaScript files
│   └── images/           # Menu images
├── templates/            # Jinja2 HTML templates
│   ├── customer_ui.html  # Customer interface
│   ├── dashboard.html    # Admin dashboard
│   ├── login.html        # Login page
│   └── chatbot.html      # Chatbot interface
├── tools/                # Development tools
├── .editorconfig         # Editor configuration
├── .env.example          # Environment variables template
├── .gitignore            # Git ignore rules
├── CHANGELOG.md          # Version history
├── CONTRIBUTING.md       # Contribution guidelines
├── LICENSE               # MIT License
├── pyproject.toml        # Python project metadata
├── README.md             # This file
├── requirements.txt      # Python dependencies
├── run.py                # Application runner
└── setup.py              # Package setup
```

---

## 🎨 Color Palette

The app uses a warm, appetizing color scheme:

- **Primary Orange**: `#FF6B35` - Stimulates appetite
- **Accent Pink**: `#FF5E78` - Warm & inviting
- **Golden Yellow**: `#FFD93D` - Premium feel
- **Dark Navy**: `#0f172a` - Modern background

---

## 🛠️ Technology Stack

### Backend
- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - ORM for database operations
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server

### Frontend
- **Vanilla JavaScript** - No framework dependencies
- **Chart.js** - Interactive charts
- **CSS3** - Glassmorphism effects
- **Google Fonts** - Outfit & Inter typography

### Database
- **SQLite** - Development (lightweight)
- **PostgreSQL** - Production (recommended)

---

## 📊 API Endpoints

### Public Endpoints
- `GET /` - Customer UI homepage
- `GET /menu` - Get menu items
- `POST /orders` - Place new order
- `GET /orders/{id}` - Get order by ID
- `GET /health` - Health check

### Admin Endpoints (Auth Required)
- `GET /dashboard` - Admin dashboard
- `GET /api/dashboard-stats` - Dashboard analytics
- `POST /api/menu/items` - Add menu item
- `PUT /api/menu/items/{id}` - Update menu item
- `DELETE /api/menu/items/{id}` - Delete menu item
- `PUT /orders/{id}/status` - Update order status

Full API documentation available at `/docs` when running locally.

---

## 🌐 Deployment

### Deploy to Vercel (Recommended)
See [DEPLOYMENT.md](./DEPLOYMENT.md) for detailed instructions.

**Quick Deploy:**
```bash
vercel
```

### Environment Variables for Production
Set these in your deployment platform:
- `SECRET_KEY` - Session secret
- `ADMIN_USERNAME` - Admin username
- `ADMIN_PASSWORD` - Admin password
- `ENVIRONMENT` - Set to `production`
- `DEBUG` - Set to `false`

---

## 🧪 Testing

Run tests with:
```bash
pytest
```

---

## 📝 License

MIT License - feel free to use this for your own projects!

---

## 🧪 Testing

Run tests with:
```bash
pytest
pytest --cov=app  # With coverage
```

---

## 🐛 Troubleshooting

### Application won't start
- Ensure Python 3.9+ is installed: `python --version`
- Check all dependencies are installed: `pip install -r requirements.txt`
- Verify `.env` file exists and has correct values
- Check port 8000 is not already in use

### Database errors
- Delete `data/restaurant_v2.db` and restart to recreate database
- Run `python scripts/force_init_db.py` to force database initialization

### Admin login not working
- Verify `ADMIN_USERNAME` and `ADMIN_PASSWORD` in `.env` file
- Clear browser cookies and try again
- Check SECRET_KEY is set in `.env`

### Import errors
- Ensure you're in the project root directory
- Activate virtual environment if using one
- Reinstall dependencies: `pip install -r requirements.txt`

### CORS errors
- Update `CORS_ORIGINS` in `.env` to include your frontend domain
- For development, set to `*` to allow all origins

---

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](./CONTRIBUTING.md) for detailed guidelines.

**Quick Start:**
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'feat: add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📧 Support

For issues or questions:
- 🐛 [Report bugs](https://github.com/YOUR_USERNAME/resturant-app/issues/new?template=bug_report.md)
- 💡 [Request features](https://github.com/YOUR_USERNAME/resturant-app/issues/new?template=feature_request.md)
- 📖 Check the [documentation](./docs/)
- 🚀 See [DEPLOYMENT.md](./docs/DEPLOYMENT.md) for deployment help

---

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](./LICENSE) file for details.

---

**Built with ❤️ for amazing food experiences! 🍔🍕**

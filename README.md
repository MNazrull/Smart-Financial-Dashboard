🚀 SmartPay: AI-Powered Financial Dashboard
SmartPay is a modern financial tracking application built with Django 5.x and PostgreSQL. It doesn't just record your expenses; it uses machine learning to predict your future spending and provides real-time currency conversion.

Status: 🚧 Work in Progress – This project is currently under active development.

✨ Key Features
Smart Analytics: Predictive budgeting using scikit-learn to estimate when your balance might run out.

Bank-Grade Security: Sensitive data like transaction amounts and balances are encrypted at the database level using django-cryptography.

Automatic Ingestion: Upload CSV bank statements to bulk-import transactions instantly.

Live Currency: Real-time exchange rates (IDR to USD) via external API integration.

Modern UI: Clean, responsive dashboard built with Tailwind CSS and interactive charts by ApexCharts.

🛠️ Tech Stack
Backend: Python 3.x, Django 5.x, Django REST Framework.

Frontend: Tailwind CSS, ApexCharts, FontAwesome.

Database: PostgreSQL (via Docker).

Analysis: Pandas, Scikit-Learn.

Security: JWT Authentication, AES Encryption.
====================================================================================================================================================================
⚙️ Installation & Setup (Development)
1. Clone the repository:
    git clone https://github.com/username/smart-finance-dashboard.git
    cd smart-finance-dashboard
2. Setup Database:
   Make sure you have Docker installed, then run:
   docker-compose up -d
3. Install Dependencies:
   pip install -r requirements.txt
  **Environment Variables:**
    Create a ".env" file and add your "SECRET_KEY" and "DATABASE_URL".
    
  **Run Migrations:**
    "python manage.py migrate"

**Start Server:**
    "python manage.py runserver"
====================================================================================================================================================================
 📈 Roadmap / Upcoming Features
- Automatic bill reminders via WhatsApp/Email.
- Nextcloud integration for secure backup storage.
- Advanced AI categorization using Natural Language Processing (NLP).
- Multi-user family accounts.

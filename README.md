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

🛠️ Known Issues:
    "Currently, adding Profiles/Transactions via Django Admin is raising a ProgrammingError due to a type mismatch between bytea (encrypted) and integer. I am          working on a custom Admin Form to handle the encryption casting properly."

<img width="1919" height="877" alt="Screenshot 2026-05-12 114330" src="https://github.com/user-attachments/assets/c5ed6d9d-118a-4528-9d06-0aa996460a2b" />
<img width="1919" height="866" alt="Screenshot 2026-05-12 114432" src="https://github.com/user-attachments/assets/7854bbe1-8fd3-4537-9ab2-e386dc978f7e" />
<img width="1919" height="879" alt="Screenshot 2026-05-12 114513" src="https://github.com/user-attachments/assets/22ecf39a-cfe7-4c06-b1d1-b3dd2ef57681" />
<img width="1918" height="868" alt="image" src="https://github.com/user-attachments/assets/1fb63374-d568-4697-8e00-c44306c648dd" />

#  News Project (Capstone)

A Django-based news application with REST API, JWT authentication, and role-based access.

---

##  Setup (with Virtual Environment)

```bash
# Clone the repo
git clone https://github.com/your-username/news_project.git
cd news_project

# Create virtual environment
python -m venv venv
venv\Scripts\activate    # On Windows
# source venv/bin/activate   # On Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Start server
python manage.py runserver

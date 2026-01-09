Product Management System (Django)

Role-Based Product Management Web Application
This is a Django-based product management system implementing user authentication, role-based access control, and product CRUD operations using a single URL configuration and a template-driven UI.
The application allows Admins to manage products and Users to view product information, demonstrating core backend and full-stack Django concepts.

---

🔑 Core Features

User Registration & Login

Role-Based Access Control (Admin / User)

Product Management (Add, Edit, Delete)

Product Listing & Product Detail View

Category-wise Product Display

Image Upload for Products

Session-Based Logout

Centralized URL Management (urls.py)

Clean and Functional UI (9 Templates)



---

👥 User Roles

👨‍💼 Admin

Add new products

Edit existing products

Delete products

Manage products with images

Full access to product operations


👤 User

View all products

View product details

Browse category-wise products

Read-only access



---

🛠️ Tech Stack

Layer	Technology

Backend	Django (Python)
Frontend	HTML, CSS, JavaScript
Authentication	Django Auth
Database	SQLite
Media Storage	Django Media Files
Version Control	Git, GitHub



---

📂 Actual Project Structure

Product_Management_/
│
├── management/                 # Main Django app
│   ├── migrations/
│   ├── templates/              # 9 HTML templates
│   │   ├── addproduct.html
│   │   ├── cateviseproduct.html
│   │   ├── editproduct.html
│   │   ├── login.html
│   │   ├── manageproduct.html
│   │   ├── nav.html
│   │   ├── register.html
│   │   ├── showproducts.html
│   │   └── singleproducts.html
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   └── views.py
│
├── product_management/         # Django project folder
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py                 # Single URL configuration
│   └── wsgi.py
│
├── media/
│   ├── photos/
│   └── product_images/
│
├── db.sqlite3
├── demo_data.py                # Demo / test data script
├── manage.py
└── README.md

📌 Note:
All routing is handled through one urls.py file, and all UI pages are rendered using 9 Django templates.


---

⚙️ Installation & Setup

1️⃣ Clone the Repository

git clone https://github.com/pranjal2111/Product_Management_.git
cd Product_Management_

2️⃣ Create Virtual Environment (Recommended)

python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows

3️⃣ Install Dependencies

pip install -r requirements.txt


---

🗄️ Database Setup

python manage.py makemigrations
python manage.py migrate

(Optional – create admin user)

python manage.py createsuperuser


---

▶️ Run the Application

python manage.py runserver

Open in browser:

http://127.0.0.1:8000/


---

🔄 Application Flow

1. User registers or logs in


2. System authenticates user role


3. Homepage displays product list


4. Admin can:

Add products

Edit products

Delete products

Upload product images



5. User can:

View all products

View product details

Browse category-wise products



6. Logout securely clears the session




---

📊 Database Design

Product model with image support

Django’s built-in User model

Role-based logic handled in views

SQLite database for simplicity and speed



---

🎯 Why This Project Matters (Recruiter View)

Demonstrates authentication & authorization

Shows real-world CRUD operations

Uses media handling in Django

Clean, simple, assignment-appropriate architecture

Suitable for:

Python Developer (Fresher)

Django Backend Developer

Internship / Placement Evaluation

---

👨‍💻 Author

Pranjal Vejani
Computer Engineering Graduate (2025)
Python & Django Developer 

🔗 GitHub: pranjal2111

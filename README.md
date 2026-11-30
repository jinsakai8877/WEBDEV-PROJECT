# Django Mini Project

## Team Members

- MD NADIM SARBAR — 2502140103
- MOHD HAMZA KHAN — 2502140043
- BISWAJIT MOHARANA — 2502140143
- JAY KUMAR MAHTO — 2502140097
- SATYAM AGGARWAL — 2502140070

## 1. Project Objective

A multi-page Django website inspired by the general layout and shopping experience of Apple.com.

The project demonstrates Django URL routing, views, template inheritance, static files, HTML, CSS, forms, and authentication.

This is an independent educational project and is not affiliated with or endorsed by Apple.

## 2. Features and Pages

| Page | URL |
|---|---|
| Home | `/` |
| Products | `/products/` |
| Product Detail | `/products/<slug>/` |
| About | `/about/` |
| Contact | `/contact/` |
| Login | `/login/` |
| Sign Up | `/signup/` |

### Main Features

- Multi-page website with Django URL routing.
- Shared header and footer using template inheritance.
- Product catalogue with category filtering and search.
- Individual product detail pages.
- Contact form with server-side validation.
- User registration and login using Django authentication.
- Password hashing and CSRF protection.
- Responsive CSS layout.

## 3. Navigation Flow

Home → Products → Product Detail → Contact / Products

The shared navigation header provides access to Home, Products, About, Contact, Login, and Sign Up.

Login and Sign Up pages link to each other.

## 4. Technologies Used

- Python
- Django
- HTML
- CSS
- SQLite

## 5. Project Structure

- `apple_site/` — Django project settings and root URL configuration.
- `store/` — Django application containing views, URLs, forms, product data, templates, and static assets.
- `manage.py` — Django command-line utility.
- `requirements.txt` — Python dependencies.
- `README.md` — Project documentation.

## 6. How to Run the Project

Clone or download the repository:

```bash
git clone https://github.com/jinsakai8877/WEBDEV-PROJECT.git
cd WEBDEV-PROJECT
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Apply database migrations:

```bash
python manage.py migrate
```

Start the development server:

```bash
python manage.py runserver
```

Open the website:

http://127.0.0.1:8000/

## 7. Forms and Authentication

- Login and registration use Django's built-in authentication system.
- Passwords are stored using Django's password-hashing mechanism.
- Forms use POST requests and CSRF protection.
- Server-side validation is implemented.
- Registration checks that the password and confirmation match.
- The contact form is a demonstration form; submitted messages are not stored.

## 8. Limitations

- The product catalogue uses static demonstration data.
- The contact form does not store submitted messages.
- Shopping cart and checkout functionality are not implemented.
- This is an independent educational project, not an official Apple website.

## 9. Product Image Assets

Product images are stored in `store/static/store/images/`.

The application uses matching local image files when available and falls back to SVG illustrations otherwise.

Supported image formats include JPG, JPEG, PNG, and WebP.

## 10. Screenshots

Selected website screenshots are included below. Additional screenshots covering all required pages should be added to the repository for submission.

<img width="1512" height="982" alt="WebPage_5" src="https://github.com/user-attachments/assets/6e403326-d8f4-45ab-a08f-6de7c73b34dd" />
<img width="1512" height="982" alt="WebPage_4" src="https://github.com/user-attachments/assets/d27f0440-4a9e-4cde-87ab-366aa83b6274" />
<img width="1512" height="982" alt="WebPage_3" src="https://github.com/user-attachments/assets/443b661b-2403-4453-b256-66126f859aaf" />
<img width="1512" height="982" alt="WebPage_2" src="https://github.com/user-attachments/assets/a47a474d-0b0d-47cc-9809-2aa18dfef6ca" />
<img width="1512" height="982" alt="WebPage_1" src="https://github.com/user-attachments/assets/b7baf800-1ea1-47fe-ba6b-560d1c55e4de" />

## 11. Project Demonstration Video

A short screen recording demonstrating the website navigation and functionality is available here:

[Watch the Project Demonstration](https://drive.google.com/file/d/1OSiW1SOKFZrRNMxWg6FMABuIfGDQJBA6/view?usp=sharing)

## 12. Repository

GitHub: https://github.com/jinsakai8877/WEBDEV-PROJECT

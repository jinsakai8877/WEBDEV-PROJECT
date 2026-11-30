<img width="1512" height="982" alt="WebPage_1" src="https://github.com/user-attachments/assets/b92c24fa-c02d-4e08-b4c5-8820f35a2566" /># Apple Store – Django Mini Project

**Student: 1.
MD NADIM SARBAR    2502140103
MOHD HAMZA KHAN    2502140043
BISWAJIT MOHARANA  2502140143
JAY KUMAR MAHTO    2502140097
SATYAM AGGARWAL    2502140070

## Objective
Multi-page Django website inspired by apple.com (light header, promo banner, hero, mega-footer; product images are original SVG illustrations in `static/store/images/`) demonstrating routing, template inheritance, static files, forms and authentication.

## Features / Pages
| Page | URL | Name |
|---|---|---|
| Home | `/` | `store:home` |
| Products (category filter) | `/products/` | `store:products` |
| Product Detail | `/products/<slug>/` | `store:product_detail` |
| About | `/about/` | `store:about` |
| Contact (form) | `/contact/` | `store:contact` |
| Login | `/login/` | `store:login` |
| Sign Up | `/signup/` | `store:signup` |
| Logout (POST) | `/logout/` | `store:logout` |

Auth uses Django's built-in system (hashed passwords, CSRF, server-side validation, password-match check).

## Navigation Flow
Home → Products → Product Detail → Contact/Products; Header → Login ⇄ Sign Up; logo/Home link on every page.

## Technologies
Python, Django, HTML, CSS, SQLite.

## Run
```
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Open http://127.0.0.1:8000/

## Structure
`apple_site/` (settings, urls) · `store/` (views, urls, forms, data, templates/store, static/store)

## Limitations
Catalogue is static demo data; contact form is demo-only (not stored); no cart/checkout. Not an official Apple website.

## Using real photos
Put images in `store/static/store/images/` named by product slug, e.g. `iphone-16-pro.jpg`, `macbook-air.png`
(slugs: iphone-16-pro, macbook-air, ipad-pro, apple-watch-series-10, airpods-pro-2, macbook-pro).
They are picked up automatically; otherwise the SVG illustration is used. Restart the server after adding files.


<img width="1512" height="982" alt="WebPage_5" src="https://github.com/user-attachments/assets/6e403326-d8f4-45ab-a08f-6de7c73b34dd" />
<img width="1512" height="982" alt="WebPage_4" src="https://github.com/user-attachments/assets/d27f0440-4a9e-4cde-87ab-366aa83b6274" />
<img width="1512" height="982" alt="WebPage_3" src="https://github.com/user-attachments/assets/443b661b-2403-4453-b256-66126f859aaf" />
<img width="1512" height="982" alt="WebPage_2" src="https://github.com/user-attachments/assets/a47a474d-0b0d-47cc-9809-2aa18dfef6ca" />
<img width="1512" height="982" alt="WebPage_1" src="https://github.com/user-attachments/assets/b7baf800-1ea1-47fe-ba6b-560d1c55e4de" />


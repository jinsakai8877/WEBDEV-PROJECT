from django.contrib import messages
from django.contrib.auth import login, logout
from django.http import Http404
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .data import CATEGORIES, PRODUCTS, get_product
from .forms import ContactForm, LoginForm, SignUpForm


def home(request):
    firsts = [next(p for p in PRODUCTS if p["category"] == c) for c in CATEGORIES]
    return render(request, "store/home.html", {"featured": PRODUCTS[:3], "featured_all": firsts[:4], "categories": CATEGORIES})


def products(request):
    category = request.GET.get("category", "")
    q = request.GET.get("q", "").strip()
    items = [p for p in PRODUCTS if p["category"] == category] if category in CATEGORIES else PRODUCTS
    if q:
        items = [p for p in items if q.lower() in (p["name"] + p["tagline"]).lower()]
    return render(request, "store/products.html", {
        "products": items, "categories": CATEGORIES, "q": q,
        "active": category if category in CATEGORIES else ""})


def product_detail(request, slug):
    product = get_product(slug)
    if product is None:
        raise Http404("Product not found")
    related = [p for p in PRODUCTS if p["category"] == product["category"] and p["slug"] != slug]
    return render(request, "store/product_detail.html", {"product": product, "related": related})


def about(request):
    return render(request, "store/about.html")


def contact(request):
    form = ContactForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        messages.success(request, "Thanks! Your message has been received (demo form, not stored).")
        return redirect("store:contact")
    return render(request, "store/contact.html", {"form": form})


def signup(request):
    form = SignUpForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Account created. Please log in.")
        return redirect("store:login")
    return render(request, "store/signup.html", {"form": form})


def login_view(request):
    form = LoginForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        messages.success(request, f"Welcome back, {form.get_user().first_name or 'there'}!")
        return redirect("store:home")
    return render(request, "store/login.html", {"form": form})


@require_POST
def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect("store:home")

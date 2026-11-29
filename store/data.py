"""Demo catalogue (static data; prices are illustrative)."""

CATEGORIES = ["iPhone", "Mac", "iPad", "Watch", "AirPods"]

PRODUCTS = [
    {"slug": "iphone-16-pro", "name": "iPhone 16 Pro", "category": "iPhone",
     "tagline": "Hello, Apple Intelligence.", "price": 119900,
     "desc": "A titanium design, a powerful A-series chip and an advanced camera system.",
     "specs": ["6.3-inch Super Retina XDR display", "Pro camera system", "All-day battery life", "USB-C"],
     "image": "iphone.svg"},
    {"slug": "macbook-air", "name": "MacBook Air", "category": "Mac",
     "tagline": "Strikingly thin. Fast. Fanless.", "price": 99900,
     "desc": "A light, silent laptop built around Apple silicon for school, work and play.",
     "specs": ["13-inch Liquid Retina display", "Apple silicon chip", "Up to 18 hours battery", "Backlit Magic Keyboard"],
     "image": "macbook-air.svg"},
    {"slug": "ipad-pro", "name": "iPad Pro", "category": "iPad",
     "tagline": "Unbelievably thin. Incredibly capable.", "price": 99900,
     "desc": "The ultimate iPad experience with a stunning OLED display and pro performance.",
     "specs": ["Ultra Retina XDR display", "Apple Pencil Pro support", "Thunderbolt / USB 4", "Face ID"],
     "image": "ipad.svg"},
    {"slug": "apple-watch-series-10", "name": "Apple Watch Series 10", "category": "Watch",
     "tagline": "Thinnest. Biggest display.", "price": 46900,
     "desc": "Track fitness, health and notifications from your wrist.",
     "specs": ["Always-on Retina display", "Water resistant", "Sleep and fitness tracking", "Fast charging"],
     "image": "watch.svg"},
    {"slug": "airpods-pro-2", "name": "AirPods Pro 2", "category": "AirPods",
     "tagline": "Rebuilt from the sound up.", "price": 24900,
     "desc": "Active noise cancellation and Adaptive Audio in a compact case.",
     "specs": ["Active Noise Cancellation", "Transparency mode", "Spatial Audio", "USB-C charging case"],
     "image": "airpods.svg"},
    {"slug": "macbook-pro", "name": "MacBook Pro", "category": "Mac",
     "tagline": "Mind-blowing. Head-turning.", "price": 169900,
     "desc": "Pro-level performance for demanding workflows, with a brilliant XDR display.",
     "specs": ["Liquid Retina XDR display", "Pro-class Apple silicon", "Up to 22 hours battery", "HDMI, SD card, MagSafe"],
     "image": "macbook-pro.svg"},
]


def get_product(slug):
    return next((p for p in PRODUCTS if p["slug"] == slug), None)


# Use a real photo if one named <slug>.jpg/.jpeg/.png/.webp exists in static/store/images/,
# otherwise fall back to the bundled SVG illustration.
from pathlib import Path

_IMG_DIR = Path(__file__).resolve().parent / "static" / "store" / "images"
for _p in PRODUCTS:
    for _ext in ("jpg", "jpeg", "png", "webp"):
        if (_IMG_DIR / f"{_p['slug']}.{_ext}").exists():
            _p["image"] = f"{_p['slug']}.{_ext}"
            break

FOOTER = [
    [("Shop and Learn", [("Store", "store:products", ""), ("Mac", "store:products", "?category=Mac"),
                         ("iPad", "store:products", "?category=iPad"), ("iPhone", "store:products", "?category=iPhone"),
                         ("Watch", "store:products", "?category=Watch"), ("AirPods", "store:products", "?category=AirPods")])],
    [("Account", [("Manage Your Apple Account", "store:login", ""), ("Apple Store Account", "store:signup", ""),
                  ("iCloud.com", "store:about", "")]),
     ("Entertainment", [("Apple TV", "store:about", ""), ("Apple Music", "store:about", "")])],
    [("Apple Store", [("Find a Store", "store:contact", ""), ("Genius Bar", "store:contact", ""),
                      ("Today at Apple", "store:about", ""), ("Ways to Buy", "store:products", "")])],
    [("For Business", [("Apple and Business", "store:about", ""), ("Shop for Business", "store:products", "")]),
     ("For Education", [("Apple and Education", "store:about", ""), ("Shop for University", "store:products", "")])],
    [("Apple Values", [("Accessibility", "store:about", ""), ("Privacy", "store:about", ""),
                       ("Support", "store:contact", "")]),
     ("About Apple", [("Newsroom", "store:about", ""), ("Contact Apple", "store:contact", "")])],
]


def footer(request):
    from django.urls import reverse
    cols = [[(h, [(t, reverse(u) + q) for t, u, q in links]) for h, links in col] for col in FOOTER]
    return {"footer_cols": cols}

from pages.home_page import HomePage

def test_search(page):
    home = HomePage(page)
    home.open()  # ✅ работает


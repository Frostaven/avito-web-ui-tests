from pages.base_page import BasePage

class HomePage(BasePage):
    URL = "https://www.avito.ru/"

    SEARCH_INPUT = "input[data-marker='search-form/suggest']"
    SEARCH_BUTTON = "button[data-marker='search-form/submit-button']"

    def open_home(self):
        self.open(self.URL)

    def search_car(self, query):
        self.page.fill(self.SEARCH_INPUT, query)
        self.page.click(self.SEARCH_BUTTON)

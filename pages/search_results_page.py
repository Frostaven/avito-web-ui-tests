from pages.base_page import BasePage

class SearchResultsPage(BasePage):
    RESULT_TITLES = "div[data-marker='item-title'] a"

    def get_first_result_title(self):
        return self.page.inner_text(self.RESULT_TITLES)

    def open_first_result(self):
        self.page.click(self.RESULT_TITLES)

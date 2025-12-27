from pages.base_page import BasePage

class AdPage(BasePage):
    AD_TITLE = "h1"

    def get_title(self):
        return self.page.inner_text(self.AD_TITLE)

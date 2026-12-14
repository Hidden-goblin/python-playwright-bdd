from playwright.sync_api import expect

from models.base_page import BasePage


class ResultPage(BasePage):

    def provide_results(self):
        _items = self.page.locator("section.product-grid > div > a")
        _results = _items.evaluate_all("""
    elements => elements.map(element => ({
        id: element.id,
        url: element.href,
        name: element.querySelector('h3')?.innerText.trim(),
        price: element.querySelector('h4')?.innerText.trim(),
        image: element.querySelector('img')?.src,
        image_alt: element.querySelector('img')?.alt
    }))
""")
        return _results

    def no_result_message(self, message: str):
        expect(self.page.get_by_text(message)).to_be_visible()
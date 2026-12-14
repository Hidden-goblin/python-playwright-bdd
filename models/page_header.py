from playwright.sync_api import expect

from models.base_page import BasePage


class PageHeader(BasePage):
    _actions = {
        "log_in": {"role": "link", "name": "Log In"},
        "sign_up": {"role": "link", "name": "Sign Up"},
        "search": {"role": "link", "name": "Search"},
        "search_input": {"role": "textbox", "name": "Search"},
        "logo": {"role": "img"},
        "logo_alt": "Sauce Demo"
    }
    def is_action_visible(self, action):
        expect(self.page.get_by_role(**self._actions[action])).to_be_visible()

    def click_action(self, action):
        self.page.get_by_role(**self._actions[action]).click()

    def do_search(self, text):
        _search_input = self.page.get_by_role(role="textbox", name="Search")
        _search_input.clear()
        _search_input.fill(text)
        _search_input.press("Enter")

    def logo_is_visible(self):
        (expect(self.page.get_by_role(**self._actions["logo"])
               .and_(self.page.get_by_alt_text(self._actions['logo_alt'])))
         .to_be_visible())
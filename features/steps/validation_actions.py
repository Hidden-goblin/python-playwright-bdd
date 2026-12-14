from behave import Then
from playwright.sync_api import expect
from logging import getLogger

from models.page_header import PageHeader
from models.result_page import ResultPage

logger = getLogger(__name__)


@Then('"{user}" would see the "{action}" header action text')
def user_see_action(context, user, action):
    try:
        _user = context.resources.get(f"users/{user.replace(' ', '').lower()}")
        _page_header = PageHeader(context.page)
        _page_header.is_action_visible(action.replace(' ', '_').lower())
        _item = context.page.get_by_role("link", name=action)
        expect(_item).to_have_attribute("href", "/account/login"), (f"attribute href is not '/account/login'."
                                                                    f" It is {_item.get_attribute('href')}")
    except AssertionError as assertion_error:
        logger.error(assertion_error)
        context.page.screenshot(path=f"failed_assertion_user_see_{action.replace(' ', '_').lower()}.png")
        raise assertion_error


@Then('"the user" would see the "sauce labs" logo')
def user_see_logo(context):
    _page_header = PageHeader(context.page)
    _page_header.logo_is_visible()


@Then(u'"the user" will see the search functionality')
def step_impl(context):
    _page_header = PageHeader(context.page)
    _page_header.is_action_visible("search_input")

@Then('"{user}" will get "{number_of_items}" results')
def validate_number_of_search_results(context, user, number_of_items):
    _result_page = ResultPage(context.page)
    _results = _result_page.provide_results()

    assert len(_results) == int(number_of_items), "Get {len(_results)} results while expecting {number_of_items} results"

@Then('"{user}" will see an explicit message "{message}"')
def search_error_message(context, user, message):
    _result_page = ResultPage(context.page)
    _result_page.no_result_message(message)

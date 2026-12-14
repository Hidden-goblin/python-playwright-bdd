from behave import When

from models.base_page import BasePage
from models.page_header import PageHeader


@When('"{user}" accesses "{url}" website')
def access_website(context, user, url):
    _base_page = BasePage(context.page, base_url=context.resources.get(url))
    _user = context.resources.get(f"users/{user.replace(" ","").lower()}")
    _base_page.navigate()

@When('"{user}" searches for "{item}"')
def search_for_item(context, user, item):
    context.pre_conditions["user"] = user
    context.pre_conditions["search"] = { "item": item }
    _page_header = PageHeader(context.page, base_url=context.resources.get("sauce-demo"))
    _page_header.do_search(item)


from behave import Given

@Given('"the user" is on the landing page')
def precondition_is_on_landing_page(context):
    _url = context.resources.get("sauce-demo")
    context.page.goto(_url)

URL = "https://sauce-demo.myshopify.com/"

from pathlib import Path

from playwright.sync_api import sync_playwright
from resources.data_provider import DataProvider


def before_all(context):

    # Initialize the shared data provider
    project_root = Path(__file__).resolve().parents[1]

    context.resources = DataProvider(
        project_root / "resources"
    )

    # Initialize Playwright
    context.playwright = sync_playwright().start()

    context.browser = context.playwright.chromium.launch(
        headless=False
    )

def before_scenario(context, scenario):

    context.browser_context = context.browser.new_context()
    context.browser_context.tracing.start(screenshots=True, snapshots=True, sources=True)
    context.page = context.browser_context.new_page()
    context.pre_conditions = {}
    context.post_conditions = {}


def after_scenario(context, scenario):

    context.browser_context.tracing.stop(path="trace.zip")
    context.browser_context.close()
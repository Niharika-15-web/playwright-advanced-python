import pytest


@pytest.fixture
def context(browser):
    context = browser.new_context(
        record_video_dir="videos/"
    )

    context.tracing.start(
        screenshots=True,
        snapshots=True,
        sources=True
    )

    yield context

    context.tracing.stop(path="trace.zip")
    context.close()


@pytest.fixture
def page(context):
    page = context.new_page()
    yield page

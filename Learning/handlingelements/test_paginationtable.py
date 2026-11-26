from playwright.sync_api import expect, Page
import pytest

@pytest.mark.skip
def test_pagination_table(page: Page):
    page.goto("https://datatables.net/examples/core/basic_init/zero_configuration.html")

    table_next_page = True

    while table_next_page:
        row = page.locator("#example tbody tr").all()
        for data in row:
            print(data.inner_text())

        next_page = page.locator("button[aria-label='Next']")
        is_disable = next_page.get_attribute("class") # extract the value of class attribute
        if "disabled" in is_disable:
            table_next_page = False
        else:
            next_page.click()

def test_filter(page: Page):
    page.goto("https://datatables.net/examples/core/basic_init/zero_configuration.html")
    select_filter = page.locator("#dt-length-0")
    select_filter.select_option(label='50')

    row = page.locator("#example tbody tr")
    print("No.of rows in a page:", row.count())
    expect(row).to_have_count(50)
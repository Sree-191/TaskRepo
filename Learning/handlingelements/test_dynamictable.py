from playwright.sync_api import expect, Page

def test_verify_chrome_cpu_load(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    table = page.locator("#taskTable tbody")
    # get all rows from the table
    rows = table.locator("tr").all()

    for row in rows:
        chrome_name = row.locator("td").nth(0).inner_text() # browser name
        if chrome_name == "Chrome":
            cpu = row.locator("td:has-text('%')").inner_text()
            print("CPU Load of Chrome: ", cpu)
            break
    cpu_load = page.locator("class='chrome-cpu'")



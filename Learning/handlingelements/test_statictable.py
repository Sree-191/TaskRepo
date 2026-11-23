from playwright.sync_api import expect, Page

def test_static_table(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    # locating table
    table = page.locator("table[name='BookTable'] tbody")
    expect(table).to_be_visible()

    #1. count total no of rows in a table
    rows = table.locator("tr")
    expect(rows).to_have_count(7)

    rows_count = rows.count()
    print("No.of rows in a table:", rows_count)

    #2. count total no of columns/headers in a table
    headers = rows.locator("th")
    expect(headers).to_have_count(4)

    header_count = headers.count()
    print("No.of headers in a table:", header_count)

    # chaining of locators

    #3. Read all the data from 2nd row of the table
    second_row_cells = rows.nth(2).locator("td")
    second_row_texts = second_row_cells.all_text_contents()
    print("2nd row data >>>>>>>", second_row_texts)

    expect(second_row_cells).to_have_text(['Learn Java', 'Mukesh', 'Java', '500'])

    # printing 2nd row data
    for text in second_row_texts:
        print(text)

    # Read all the data from table (excluding headers)
    all_row_data = rows.all()

    print("Printing data from all rows and columns")
    for row in all_row_data[1:]:
        cols = row.locator("td").all_inner_texts()
        print(cols)

    #4. Print book name where author is Mukesh
    print("Printing book names written by Mukesh")
    for row in all_row_data[1:]:
        author_name = row.locator("td").nth(1).inner_text()
        if author_name == "Amit":
            book_name = row.locator("td").nth(0).inner_text()
            print(f"{author_name} \t {book_name}")

    #5. Calculate total price of all the books
    print("Printing total price of all the books")
    total_price = 0
    for row in all_row_data[1:]:
        price = row.locator("td").nth(3).inner_text()
        total_price+=int(price)
    print("Total Price:", total_price)
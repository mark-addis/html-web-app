from playwright.sync_api import Page, expect

# Tests for your routes go here

# === Example Code Below ===

"""
We can get an emoji from the /emoji page
"""
def test_get_emoji(page, test_web_address): # Note new parameters
    # We load a virtual browser and navigate to the /emoji page
    page.goto(f"http://{test_web_address}/emoji")

    # We look at the <strong> tag
    strong_tag = page.locator("strong")

    # We assert that it has the text ":)"
    expect(strong_tag).to_have_text(":)")

# === End Example Code ===

'''
We get Bye! from /goodbye
'''
def test_get_goodbye(page, test_web_address):
    page.goto(f'http://{test_web_address}/goodbye')

    strong_tag = page.locator("strong")

    expect(strong_tag).to_have_text('Bye!')


"""
GET album by ID
"""
def test_get_album_by_id(db_connection, page, test_web_address):
    db_connection.seed("seeds/music_library.sql")
    page.goto(f"http://{test_web_address}/albums")

    page.click("text=Doolittle")
    year_element = page.locator(".t-release-year")
    expect(year_element).to_have_text("Release Year: 1989")
    author_element = page.locator(".t-artist")
    expect(author_element).to_have_text("Artist: Pixies")

"""
GET aurthos by ID
"""
def test_get_artist_by_id(db_connection, page, test_web_address):
    db_connection.seed("seeds/music_library.sql")
    page.goto(f"http://{test_web_address}/albums")

    page.click("text=Doolittle")
    year_element = page.locator(".t-release-year")
    expect(year_element).to_have_text("Release Year: 1989")
    author_element = page.locator(".t-artist")
    expect(author_element).to_have_text("Artist: Pixies")

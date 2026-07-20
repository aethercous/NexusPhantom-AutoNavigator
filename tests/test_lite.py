from src.browser_lite import open_page

def test_example():
    page = open_page("https://example.com")
    assert "Example" in page["title"] or "example" in page["text"].lower()

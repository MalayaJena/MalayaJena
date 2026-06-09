import unittest

from app import LINKS, render_about_page, render_home_page


class HomePageTest(unittest.TestCase):
    def test_home_page_renders_title_and_links(self):
        html = render_home_page()

        self.assertIn("<title>My Links</title>", html)
        self.assertIn("<h1>My Links</h1>", html)
        self.assertIn('<a href="/about">About</a>', html)
        self.assertEqual(3, len(LINKS))

        for name, url in LINKS:
            self.assertIn(f'<a href="{url}">{name}</a>', html)

    def test_about_page_renders_heading_and_paragraph(self):
        html = render_about_page()

        self.assertIn("<title>About</title>", html)
        self.assertIn("<h1>About</h1>", html)
        self.assertIn("<p>This is my personal link page.</p>", html)


if __name__ == "__main__":
    unittest.main()

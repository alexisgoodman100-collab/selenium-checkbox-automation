import unittest
from checkbox_automation import created_driver, open_page, wait_for_checkbox_two, click_checkbox_one, uncheck_checkbox_two

class TestCheckboxes(unittest.TestCase):
    def setUp(self):
        self.driver = created_driver()
        open_page(self.driver)
    def test_wait_for_checkbox_two(self):
        wait_for_checkbox_two(self.driver)

    def test_click_checkbox_one(self):
        click_checkbox_one(self.driver)

    def test_uncheck_checkbox_two(self):
        uncheck_checkbox_two(self.driver)

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()

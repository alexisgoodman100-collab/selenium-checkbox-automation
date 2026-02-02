# test_login.py
import unittest
from auto_assert import create_driver, enter_username, enter_password, verify_message, logout

class TestLogin(unittest.TestCase):

    def setUp(self):
        self.driver = create_driver()

    def test_valid_login(self):
        enter_username(self.driver, "tomsmith")
        enter_password(self.driver, "SuperSecretPassword!")
        login_msg = verify_message(self.driver)
        self.assertIn("Welcome to the Secure Area", login_msg)

    # <-- put assertRaises tests below
    def test_enter_username_invalid(self):
        with self.assertRaises(TypeError):
            enter_username(self.driver, None)

    def test_verify_message_missing_element(self):
        self.driver.get("https://the-internet.herokuapp.com")
        from selenium.common.exceptions import TimeoutException
        with self.assertRaises(TimeoutException):
            verify_message(self.driver)

    def tearDown(self):
        self.driver.quit() 

if __name__ == "__main__":
    unittest.main()

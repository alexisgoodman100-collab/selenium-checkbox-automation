# automation.py
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def create_driver():
    """
    Creates a Chrome WebDriver using Selenium Manager automatically.
    No manual chromedriver.exe required.
    """
    driver = webdriver.Chrome()  # Selenium Manager auto-handles ChromeDriver
    driver.get("https://the-internet.herokuapp.com/login")  # Example login page
    return driver

def enter_username(driver, username):
    username_field = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "username"))
    )
    username_field.send_keys(username)

def enter_password(driver, password):
    password_field = driver.find_element(By.ID, "password")
    password_field.send_keys(password + Keys.ENTER)

def verify_message(driver):
    message_head = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "subheader"))
    )
    return message_head.text

def logout(driver):
    logout_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[.//text()[contains(.,'Logout')]]"))
    )
    logout_btn.click()


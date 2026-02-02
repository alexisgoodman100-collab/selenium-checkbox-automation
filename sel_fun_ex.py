from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

my_serv = Service(executable_path= "chromedriver.exe")
my_driver = webdriver.Chrome(service=my_serv)
my_driver.get("https://the-internet.herokuapp.com/login")

def username_field(my_driver):
    WebDriverWait(my_driver, 10).until(
        EC.presence_of_element_located((By.ID, "username"))
    )

def enter_username(my_driver, username):
    my_username=my_driver.find_element(By.ID, "username")
    my_username.send_keys(username)

def enter_password(my_driver, password):
    my_password = my_driver.find_element(By.ID, "password")
    my_password.send_keys(password + Keys.ENTER)

def verify_message_wait(my_driver,text):
    WebDriverWait(my_driver, 9).until(
        EC.presence_of_element_located((By.CLASS_NAME, "subheader"))

    )
def verify_message(my_driver):
    message_head = my_driver.find_element(By.CLASS_NAME, "subheader")
    return message_head.text
    print(f"message displayed: {message_head.text}")
    print(f"DEBUG: Found text -> '{message_head.text}'")
    print(f"DEBUG (stripped): '{message_head.text.strip()}'")

def logout_button(my_driver):
    WebDriverWait(my_driver, 9).until(
        EC.visibility_of_element_located((By.XPATH, "//a[.//text()[contains(.,'Logout')]]"))
    )
    logout = my_driver.find_element(By.XPATH, "//a[.//text()[contains(.,'Logout')]]")
    logout.click()


if __name__ == "__main__":
    username_field(my_driver)
    enter_username(my_driver,"tomsmith")
    enter_password(my_driver,"SuperSecretPassword!")
    verify_message_wait(my_driver, "Welcome to Secure Area. When you are done click logout below.")
    verify_message(my_driver)
    logout_button(my_driver)
    time.sleep(15)
    my_driver.quit()





from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def created_driver():
    driver = webdriver.Chrome()
    return driver

def open_page(driver):
    driver.get("https://the-internet.herokuapp.com/checkboxes")

def wait_for_checkbox_two(driver):
    WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//input[@type='checkbox'][2]"))
    )

def click_checkbox_one(driver):
    checkbox_one = driver.find_element(By.XPATH, "//input[@type='checkbox'][1]")
    checkbox_one.click()

def uncheck_checkbox_two(driver):
    checkbox_two = driver.find_element(By.XPATH, "//input[@type='checkbox'][2]")
    checkbox_two.click()






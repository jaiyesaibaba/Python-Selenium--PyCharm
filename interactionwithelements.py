from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Initialize WebDriver
driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/html/html_forms.asp")

# Input text into the field
input_field = driver.find_element(By.ID, "fname")
input_field.clear()
input_field.send_keys("John Doe")

# Submit the form
submit_btn = driver.find_element(By.XPATH, "//input[@type='submit']")
submit_btn.click()

time.sleep(2)
driver.quit()

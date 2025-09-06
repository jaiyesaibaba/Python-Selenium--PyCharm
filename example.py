from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Initialize WebDriver
driver = webdriver.Chrome()

# Open a test website
driver.get("https://www.example.com")
driver.maximize_window()

print("Current URL:", driver.current_url)
print("Page title:", driver.title)

time.sleep(5)
driver.quit()

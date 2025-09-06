from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Initialize WebDriver
driver = webdriver.Chrome()
driver.get("https://www.selenium.dev/documentation/webdriver/")

# Scroll down
driver.execute_script("window.scrollTo(0, 1000);")
time.sleep(2)

# Take screenshot
driver.save_screenshot("page.png")

driver.quit()

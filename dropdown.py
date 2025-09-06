from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

# Initialize WebDriver
driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/tags/tryit.asp?filename=tryhtml_select")

# Switch to iframe
driver.switch_to.frame("iframeResult")

# Locate dropdown and select option
dropdown = Select(driver.find_element(By.TAG_NAME, "select"))
dropdown.select_by_visible_text("Saab")

time.sleep(2)
driver.quit()

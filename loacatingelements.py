from selenium import webdriver
from selenium.webdriver.common.by import By

# Initialize WebDriver
driver = webdriver.Chrome()
driver.get("https://www.python.org")

# Find the search bar using ID
search_box = driver.find_element(By.ID, "id-search-field")
search_box.send_keys("Selenium")

# Find the submit button using XPath
submit_btn = driver.find_element(By.XPATH, "//button[@type='submit']")
submit_btn.click()

print("Search performed!")

driver.quit()

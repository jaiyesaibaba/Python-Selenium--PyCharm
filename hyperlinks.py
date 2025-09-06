from selenium import webdriver
from selenium.webdriver.common.by import By

# Initialize WebDriver
driver = webdriver.Chrome()
driver.get("https://www.python.org")

# Find by name
search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("automation")

# Find all links
links = driver.find_elements(By.TAG_NAME, "a")
for link in links:
    print(link.text)

driver.quit()

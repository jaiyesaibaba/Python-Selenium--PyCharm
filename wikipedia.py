from selenium import webdriver

# Initialize WebDriver
driver = webdriver.Chrome()
driver.get("https://www.wikipedia.org")
print("Page Title:", driver.title)
driver.quit()

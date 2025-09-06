from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Initialize WebDriver
driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/jsref/tryit.asp?filename=tryjsref_win_open")

driver.switch_to.frame("iframeResult")
driver.find_element(By.XPATH, "//button[text()='Try it']").click()

# Switch to new window
window_handles = driver.window_handles
driver.switch_to.window(window_handles[1])
print("New window title:", driver.title)

driver.close()
driver.switch_to.window(window_handles[0])

driver.quit()

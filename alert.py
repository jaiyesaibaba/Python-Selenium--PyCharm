from selenium import webdriver
from selenium.webdriver.common.by import By
import time
# Initialize WebDriver
driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/js/tryit.asp?filename=tryjs_alert")

driver.switch_to.frame("iframeResult")
driver.find_element(By.XPATH, "//button[text()='Try it']").click()

# Switch to alert and accept
alert = driver.switch_to.alert
print("Alert text:", alert.text)
alert.accept()

time.sleep(2)
driver.quit()

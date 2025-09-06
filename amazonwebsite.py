from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time



# Initialize WebDriver
driver = webdriver.Chrome()

try:
    # Step 1: Open Amazon
    driver.get('https://www.amazon.com/')
    driver.maximize_window()

    # Step 2: Search for a product
    search_box = driver.find_element(By.ID, 'twotabsearchtextbox')
    search_box.send_keys('laptop')
    search_box.send_keys(Keys.RETURN)
    time.sleep(3)  # wait for results

    # Step 3: Extract product titles
    products = driver.find_elements(By.XPATH, "//span[@class='a-size-medium a-color-base a-text-normal']")
    product_titles = [product.text for product in products[:5]]  # first 5 products

    # Step 4: Print and save product titles
    for idx, title in enumerate(product_titles, 1):
        print(f"{idx}. {title}")
    with open('amazon_products.txt', 'w', encoding='utf-8') as f:
        for title in product_titles:
            f.write(title + '\n')

    # Step 5: Take screenshot of results
    driver.save_screenshot('amazon_search_results.png')

finally:
    driver.quit()

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.saucedemo.com/")
wait = WebDriverWait(driver, 10)
username = wait.until(EC.element_to_be_clickable((By.ID, "user-name")))
username.send_keys("standard_user")
password = wait.until(EC.element_to_be_clickable((By.NAME, "password")))
password.send_keys("secret_sauce")
login_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#login-button")))
login_btn.click()
title = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "title")))
print("Page Title:", title.text)
product_names = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "inventory_item_name")))
print("\nProduct Names:")
for name in product_names:
    print(name.text)
product_prices = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "inventory_item_price")))
print("\nProduct Prices:")
for price in product_prices:
    print(price.text)
add_to_cart_buttons = wait.until(EC.presence_of_all_elements_located((By.XPATH, "//button[contains(text(),'Add to cart')]")))
add_to_cart_buttons[3].click()
print("\n4th product added to cart successfully!")
driver.quit()






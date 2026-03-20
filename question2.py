from time import sleep

from selenium.webdriver import Chrome, ChromeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

o = ChromeOptions()
o.add_experimental_option("detach", True)
# o.add_argument("--headless")
driver = Chrome(options=o)
driver.maximize_window()

driver.get("https://www.saucedemo.com/")

wait = WebDriverWait(driver, 10)
wait.until(EC.visibility_of_element_located((By.XPATH, '//input[@id="user-name"]'))).send_keys("standard_user")
wait.until(EC.visibility_of_element_located((By.ID, "password"))).send_keys("secret_sauce")
wait.until(EC.visibility_of_element_located((By.XPATH, '//input[@id="login-button"]'))).click()

title = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, 'title')))
print(f"Title - {title.text}")

productsName = driver.find_elements(By.XPATH, '//div[@class="inventory_list"]//div[@class="inventory_item"]//div[@class="inventory_item_description"]//div[@class="inventory_item_label"]//a//div[@class="inventory_item_name "]')
productsPrice = driver.find_elements(By.XPATH, '//div[@class="inventory_list"]//div[@class="inventory_item"]//div[@class="inventory_item_description"]//div[@class="pricebar"]//div[@class="inventory_item_price"]')

for i in range(len(productsName)):
    print(f"{productsName[i].text} - {productsPrice[i].text}")

# For add to cart button working
sleep(2)

wait.until(EC.visibility_of_element_located((By.XPATH, '//div[@class="inventory_item"][4]//div[@class="inventory_item_description"]//div[@class="pricebar"]//button[text()="Add to cart"]'))).click()

# Remove comment after working is visible
# driver.quit()
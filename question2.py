from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.shine.com/registration/")

wait = WebDriverWait(driver, 15)

upload_input = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='file']")))
upload_input.send_keys("C:\\Users\\YourUsername\\Desktop\\resume.pdf")

file_name = wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(),'resume')]")))
print(file_name.text)

driver.quit()


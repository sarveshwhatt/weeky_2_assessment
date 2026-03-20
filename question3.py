from selenium.webdriver import Edge,EdgeOptions
from selenium.webdriver.common.by import By
o = EdgeOptions()
o.add_experimental_option('detach', True)
driver = Edge(options=o)

driver.maximize_window()
driver.implicitly_wait(15)

driver.get('https://www.shine.com/registration/')
driver.find_element(By.XPATH,"//input[@id='id_file']").send_keys(r"D:\Extra work\OOPS concepts.docx")

driver.quit()
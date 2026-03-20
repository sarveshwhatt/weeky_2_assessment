from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.prokabaddi.com/")

wait = WebDriverWait(driver, 15)

standings_tab = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(),'Standings')]")))
standings_tab.click()

team_row = wait.until(EC.presence_of_element_located((By.XPATH, "//tr[.//p[contains(text(),'Jaipur Pink Panthers')]]")))

cells = team_row.find_elements(By.TAG_NAME, "td")

matches_played = cells[2].text
won = cells[3].text
lost = cells[4].text
score_diff = cells[5].text
points = cells[6].text

print("Matches Played:", matches_played)
print("Won:", won)
print("Lost:", lost)
print("Score Difference:", score_diff)
print("Points:", points)

driver.quit()




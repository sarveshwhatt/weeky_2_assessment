from selenium.webdriver import Chrome, ChromeOptions
from selenium.webdriver.common.by import By

o = ChromeOptions()
o.add_experimental_option("detach", True)
o.add_argument("--headless")
driver = Chrome(options=o)
driver.maximize_window()

driver.get("https://www.prokabaddi.com/")

driver.implicitly_wait(15)

driver.find_element(By.XPATH,"//span[text()='Standings']").click()

played = driver.find_element(By.XPATH,"(//div[@class='table-data matches-play'])[9]").text
won = driver.find_element(By.XPATH,"(//div[@class='table-data matches-won'])[9]").text
lost = driver.find_element(By.XPATH,"(//div[@class='table-data matches-lost'])[9]").text
score_diff = driver.find_element(By.XPATH,"(//div[@class='table-data score-diff'])[9]").text
points = driver.find_element(By.XPATH,"(//div[@class='table-data points'])[9]").text

print(f'Matches played: {played}')
print(f'Matches won is {won}')
print(f'Matches lost is {lost}')
print(f'Score diff is {score_diff}')
print(f'Points is {points}')






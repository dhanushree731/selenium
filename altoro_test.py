from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time, os

# Settings
USERNAME = "jsmith"
PASSWORD = "demo1234"
BASE_URL = "https://demo.testfire.net"

# Create output folder
os.makedirs("screenshots", exist_ok=True)

# Open browser
driver = webdriver.Chrome()  # Requires Chrome installed
driver.get(BASE_URL)

# 1) Home
driver.save_screenshot("screenshots/01_home.png")

# 2) Go to Sign In page
driver.get(f"{BASE_URL}/login.jsp")
driver.save_screenshot("screenshots/02_login.png")

# 3) Login
driver.find_element(By.NAME, "uid").send_keys(USERNAME)
driver.find_element(By.NAME, "passw").send_keys(PASSWORD)
driver.find_element(By.NAME, "btnSubmit").click()

WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "MenuHyperLink1")))
driver.save_screenshot("screenshots/03_after_login.png")

# 4) View Account Summary
driver.find_element(By.ID, "MenuHyperLink1").click()
time.sleep(2)
driver.save_screenshot("screenshots/04_account_summary.png")

# 5) View Recent Transactions
driver.find_element(By.ID, "MenuHyperLink2").click()
time.sleep(2)
driver.save_screenshot("screenshots/05_recent_transactions.png")

# 6) Transfer Funds
driver.find_element(By.ID, "MenuHyperLink3").click()
time.sleep(2)
driver.save_screenshot("screenshots/06_transfer_funds.png")

# 7) Search News Articles
driver.find_element(By.ID, "MenuHyperLink4").click()
time.sleep(2)
driver.save_screenshot("screenshots/07_search_news.png")

# Close
driver.quit()
print("Done! Screenshots saved in 'screenshots' folder.")

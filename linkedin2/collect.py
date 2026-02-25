from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time
import os

# Create data directory if it doesn't exist
if not os.path.exists('data'):
    os.makedirs('data')

# Setup Chrome options
chrome_options = Options()
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")

try:
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    # Go to LinkedIn login page
    driver.get("https://www.linkedin.com/login")
    time.sleep(3)

    # Login
    email = driver.find_element(By.ID, "username")
    password = driver.find_element(By.ID, "password")

    # Replace with your LinkedIn credentials
    email.send_keys("tanishqkr14@gmail.com")  # Replace with your email
    password.send_keys("M.X24:2TZ?EB&a'")        # Replace with your password
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    time.sleep(5)  # Wait for login to complete

    file = 0
    for i in range(1, 10):
        driver.get(f"https://www.linkedin.com/search/results/people/?geoUrn=%5B%22106442238%22%5D&keywords=software%20developer%20engineer&origin=FACETED_SEARCH&page={i}&searchId=b309b7ee-540b-4197-896c-e811c8749457&sid=%2CfZ")
        time.sleep(3)

        elems = driver.find_elements(By.CSS_SELECTOR, "div[data-view-name='search-entity-result-universal-template']")
        print(f"Found {len(elems)} elements on page {i}")
        
        for elem in elems:
            try:
                d = elem.get_attribute("outerHTML")
                with open(f"data/{file}.html", "w", encoding="utf-8") as f:
                    f.write(d)
                file += 1
                print(f"Saved element {file}")
            except Exception as e:
                print(f"Error saving element {file}: {e}")

        time.sleep(2)

except Exception as e:
    print(f"Error occ urred: {e}")
finally:
    if 'driver' in locals():
        driver.quit()
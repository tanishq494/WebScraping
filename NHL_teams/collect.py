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

    file = 0
    for i in range(1, 25):
        driver.get(f"https://www.scrapethissite.com/pages/forms/?page_num={i}")
        time.sleep(1)

        elems = driver.find_elements(By.CLASS_NAME, "team")
        print(f'found {len(elems)} elements on {i} page')

        for elem in elems:
            try:
                d = elem.get_attribute("outerHTML")
                with open(f"data/{file}.html", "w", encoding="utf-8") as f:
                    f.write(d)
                file += 1
                print(f"saved element {file}")
            except Exception as e:
                print(f"Error saving element {file}: {e}")
        time.sleep(2)

except Exception as e:
    print(f"Error occurred: {e}")
finally:
    if 'driver' in locals():
        driver.quit()
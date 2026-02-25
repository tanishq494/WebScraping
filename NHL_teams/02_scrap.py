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
from bs4 import BeautifulSoup

chrome_options = Options()
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")


try:
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    # Go to LinkedIn login page
    driver.get("https://www.scrapethissite.com/pages/forms/")
    time.sleep(2)

    search = driver.find_element(By.CLASS_NAME, "form-control")
    search.send_keys("Atlanta Thrashers")
    # use a CSS selector for multiple classes (CLASS_NAME cannot contain spaces)
    driver.find_element(By.CSS_SELECTOR, ".btn.btn-primary").click()
    time.sleep(2)

    elems = driver.find_elements(By.CLASS_NAME, "team")
    print(f'found {len(elems)} elements')

    for elem in elems:
        try:
            d = elem.get_attribute("outerHTML")
            soup = BeautifulSoup(d, 'html.parser')

            team_elem = soup.find('td', class_='name')
            sname = team_elem.text.strip() if team_elem else ""

            year_elem = soup.find('td', class_='year')
            year = year_elem.text.strip() if year_elem else ""
        
            wins_elem = soup.find('td', class_='wins')
            wins = wins_elem.text.strip() if wins_elem else ""

            losses_elem = soup.find('td', class_='losses')
            losses = losses_elem.text.strip() if losses_elem else ""        

            points_elem = soup.find('td', class_='points')
            points = points_elem.text.strip() if points_elem else ""

            # safely check class attribute contains 'pct'
            pct_elem = soup.find('td', class_=lambda x: x and 'pct' in x)
            pct = pct_elem.text.strip() if pct_elem else ""

            gf_elem = soup.find('td', class_='gf')
            gf = gf_elem.text.strip() if gf_elem else ""
            
            ga_elem = soup.find('td', class_='ga')
            ga = ga_elem.text.strip() if ga_elem else ""

            # safely check class attribute contains 'diff'
            diff_elem = soup.find('td', class_=lambda x: x and 'diff' in x)
            diff = diff_elem.text.strip() if diff_elem else ""

            print(f"Team: {sname}, Year: {year}, Wins: {wins}, Losses: {losses}, Points: {points}, Pct: {pct}, GF: {gf}, GA: {ga}, Diff: {diff}")
        
        except Exception as e:
            print(f"Error processing element: {e}")

except Exception as e:
    print(f"Error occ urred: {e}")
finally:
    if 'driver' in locals():
        driver.quit()
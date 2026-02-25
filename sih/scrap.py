from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException
import time

# Initialize the driver
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    file = 0
    driver.get("https://www.sih.gov.in/sih2025PS")
    time.sleep(3)  # Wait for initial page load

    while True:
        # Wait for table to load
        elems = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "tr.odd, tr.even")))
        print(f"Found {len(elems)} elements on current page")

        # Process elements on current page
        for elem in elems:
            try:
                d = elem.get_attribute("outerHTML")
                with open(f"data/{file}.html", "w", encoding="utf-8") as f:
                    f.write(d)
                print(f"Saved element {file}")
                file += 1
            except Exception as e:
                print(f"Error saving element {file}: {e}")

        try:
            # Find and check next button
            next_button = wait.until(EC.presence_of_element_located((By.ID, "dataTablePS_next")))
            
            if 'disabled' in next_button.get_attribute('class'):
                print("Reached last page")
                break
            
            # Click next button and wait
            next_button.click()
            time.sleep(2)  # Wait for page transition
            
        except NoSuchElementException:
            print("Could not find next button")
            break
        except Exception as e:
            print(f"Error navigating to next page: {e}")
            break

except TimeoutException:
    print("Timed out waiting for elements to load")
except Exception as e:
    print(f"An error occurred: {e}")
finally:
    print(f"Total elements saved: {file}")
    driver.quit()  # Using quit() instead of close()
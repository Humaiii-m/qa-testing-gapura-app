from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException, WebDriverException
import os
import time

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 30)

screenshot = "03-test-evidence/selenium/public/TC-PUB-003_selenium_01.png"

try:
    url = "https" + "://" + "gapuraapp.com" + "/umkm"
    driver.get(url)

    search = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'input[placeholder="Produk / nama toko..."]')
        )
    )

    search.clear()
    search.send_keys("Ayyana Dessert")
    search.send_keys(Keys.ENTER)

    result = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//*[contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'ayyana dessert')]")
        )
    )

    os.makedirs(os.path.dirname(screenshot), exist_ok=True)
    driver.save_screenshot(screenshot)

    print("TEST CASE: TC-PUB-003")
    print("Kata kunci: Ayyana Dessert")
    print("Hasil ditemukan:", result.text)
    print("STATUS: PASS")
    print("Evidence:", screenshot)

except TimeoutException:
    os.makedirs(os.path.dirname(screenshot), exist_ok=True)
    driver.save_screenshot(screenshot)

    print("TEST CASE: TC-PUB-003")
    print("STATUS: FAIL")
    print("Actual Result: Toko Ayyana Dessert tidak ditemukan setelah pencarian.")
    print("Evidence:", screenshot)

except WebDriverException as e:
    print("TEST CASE: TC-PUB-003")
    print("STATUS: BLOCKED")
    print("Kendala browser:", str(e))

finally:
    input("Tekan ENTER untuk menutup Chrome...")
    driver.quit()

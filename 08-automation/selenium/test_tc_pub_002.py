from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException
import os

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 30)

screenshot = "03-test-evidence/selenium/public/TC-PUB-002_selenium_01.png"

try:
    url = "https" + "://" + "gapuraapp.com" + "/umkm"
    driver.get(url)

    cards = wait.until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "a[href*='/umkm/'], button")
        )
    )

    visible_cards = [card for card in cards if card.is_displayed()]

    if not visible_cards:
        raise TimeoutException("Daftar UMKM tidak ditemukan.")

    os.makedirs(os.path.dirname(screenshot), exist_ok=True)
    driver.save_screenshot(screenshot)

    print("TEST CASE: TC-PUB-002")
    print("Jumlah elemen kandidat:", len(visible_cards))
    print("STATUS: PASS")
    print("Evidence:", screenshot)

except TimeoutException as e:
    os.makedirs(os.path.dirname(screenshot), exist_ok=True)
    driver.save_screenshot(screenshot)

    print("TEST CASE: TC-PUB-002")
    print("STATUS: FAIL")
    print("Actual Result:", str(e))
    print("Evidence:", screenshot)

except WebDriverException as e:
    print("TEST CASE: TC-PUB-002")
    print("STATUS: BLOCKED")
    print("Kendala browser:", str(e))

finally:
    input("Tekan ENTER untuk menutup Chrome...")
    driver.quit()


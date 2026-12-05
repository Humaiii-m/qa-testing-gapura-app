



from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 30)

screenshot = "03-test-evidence/selenium/public/TC-PUB-001_selenium_01.png"

try:
    url = "https" + "://" + "gapuraapp.com" + "/umkm"
    driver.get(url)

    heading = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//h1[contains(., 'Jelajahi Semua UMKM')]")
        )
    )

    search = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'input[placeholder="Produk / nama toko..."]')
        )
    )

    os.makedirs(os.path.dirname(screenshot), exist_ok=True)
    driver.save_screenshot(screenshot)

    print("TEST CASE: TC-PUB-001")
    print("Actual Result: Halaman UMKM berhasil dibuka.")
    print("Judul:", heading.text)
    print("Kolom pencarian tampil:", search.is_displayed())
    print("STATUS: PASS")
    print("Evidence:", screenshot)

except Exception as e:
    os.makedirs(os.path.dirname(screenshot), exist_ok=True)
    driver.save_screenshot(screenshot)

    print("TEST CASE: TC-PUB-001")
    print("STATUS: FAIL")
    print("Error:", str(e))
    print("Evidence:", screenshot)

finally:
    input("Tekan ENTER untuk menutup Chrome...")
    driver.quit()

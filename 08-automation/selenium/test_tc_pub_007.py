from pathlib import Path
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

PROJECT_DIR = Path(__file__).resolve().parents[2]

EVIDENCE_DIR = PROJECT_DIR / "03-test-evidence" / "selenium" / "public"
EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)

SCREENSHOT_PATH = EVIDENCE_DIR / "TC-PUB-007_selenium_01.png"

url = "https" + "://" + "gapuraapp.com" + "/umkm"

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 20)

try:
    driver.maximize_window()
    driver.get(url)

    wait.until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )

    time.sleep(3)

    print("Halaman UMKM berhasil dibuka.")

    # Cari kolom pencarian.
    search_input = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'input[placeholder="Produk / nama toko..."]')
        )
    )

    # Cari Ayyana Dessert.
    search_input.clear()
    search_input.send_keys("Ayyana Dessert")
    search_input.send_keys(Keys.ENTER)

    time.sleep(4)

    print("Pencarian Ayyana Dessert selesai.")

    # Cari tautan menuju detail toko.
    links = driver.find_elements(
        By.CSS_SELECTOR, "a[href*='/umkm/']"
    )

    detail_link = None

    for link in links:
        if link.is_displayed() and "ayyana dessert" in link.text.lower():
            detail_link = link
            break

    if detail_link is None:
        print("Tautan detail Ayyana Dessert tidak ditemukan.")
        print("HASIL SELENIUM: PERLU PEMERIKSAAN")
    else:
        driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            detail_link
        )

        detail_link.click()
        time.sleep(4)

        page_text = driver.find_element(
            By.TAG_NAME, "body"
        ).text.lower()

        checks = {
            "Nama toko": "ayyana dessert" in page_text,
            "Menu": "menu" in page_text,
            "Produk": "produk" in page_text
        }

        print("\nHasil pemeriksaan halaman detail:")

        for name, result in checks.items():
            print(
                name,
                ":",
                "DITEMUKAN" if result else "TIDAK DITEMUKAN"
            )

        if all(checks.values()):
            print("\nHASIL SELENIUM: PASS")
        else:
            print("\nHASIL SELENIUM: PERLU PEMERIKSAAN")

except TimeoutException:
    print("HASIL SELENIUM: BLOCKED / TIMEOUT")

except Exception as error:
    print("HASIL SELENIUM: ERROR")
    print(error)

finally:
    try:
        driver.save_screenshot(str(SCREENSHOT_PATH))
        print("\nEvidence tersimpan:", SCREENSHOT_PATH)
    except Exception as error:
        print("Gagal menyimpan screenshot:", error)

    input("\nTekan ENTER untuk menutup Chrome...")
    driver.quit()

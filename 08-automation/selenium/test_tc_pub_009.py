from pathlib import Path
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

PROJECT_DIR = Path(__file__).resolve().parents[2]
EVIDENCE_DIR = PROJECT_DIR / "03-test-evidence" / "selenium" / "public"
EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)

SCREENSHOT_PATH = EVIDENCE_DIR / "TC-PUB-009_selenium_01.png"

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

    # Cari toko Ayyana Dessert.
    search = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'input[placeholder="Produk / nama toko..."]')
        )
    )

    search.clear()
    search.send_keys("Ayyana Dessert")
    search.submit()
    time.sleep(3)

    # Buka halaman detail toko.
    links = driver.find_elements(By.CSS_SELECTOR, "a[href*='/umkm/']")
    store_link = None

    for link in links:
        if link.is_displayed() and "ayyana dessert" in link.text.lower():
            store_link = link
            break

    if store_link is None:
        print("Toko Ayyana Dessert tidak ditemukan.")
        print("HASIL SELENIUM: PERLU PEMERIKSAAN")
    else:
        store_link.click()
        time.sleep(4)

        # Cari produk Sumpia Abon Sapi.
        product_elements = driver.find_elements(
            By.XPATH,
            "//*[contains(translate(normalize-space(.), "
            "'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), "
            "'sumpia abon sapi')]"
        )

        product_element = None

        for element in product_elements:
            if element.is_displayed() and element.text.strip().lower() == "sumpia abon sapi":
                product_element = element
                break

        if product_element is None:
            print("Produk Sumpia Abon Sapi tidak ditemukan.")
            print("HASIL SELENIUM: PERLU PEMERIKSAAN")
        else:
            driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center'});",
                product_element
            )
            product_element.click()
            time.sleep(3)

            page_text = driver.find_element(
                By.TAG_NAME, "body"
            ).text.lower()

            checks = {
                "Nama produk": "sumpia abon sapi" in page_text,
                "Harga": "rp" in page_text,
                "Deskripsi": "deskripsi" in page_text,
                "Tombol Pesan Sekarang": "pesan sekarang" in page_text
            }

            print("\nHasil pemeriksaan detail produk:")
            for name, result in checks.items():
                print(name, ":", "DITEMUKAN" if result else "TIDAK DITEMUKAN")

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

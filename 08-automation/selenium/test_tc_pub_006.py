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

SCREENSHOT_PATH = EVIDENCE_DIR / "TC-PUB-006_selenium_01.png"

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

    # Cari elemen kategori Kuliner.
    elements = driver.find_elements(
        By.XPATH, "//*[normalize-space()='Kuliner']"
    )

    filter_element = None

    for element in elements:
        if element.is_displayed():
            filter_element = element
            break

    if filter_element is None:
        print("Filter Kuliner tidak ditemukan.")
        print("HASIL SELENIUM: PERLU PEMERIKSAAN")
    else:
        driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            filter_element
        )

        filter_element.click()
        time.sleep(3)

        page_text = driver.find_element(
            By.TAG_NAME, "body"
        ).text.lower()

        if "kuliner" in page_text:
            print("Kategori Kuliner ditemukan pada halaman.")
            print("HASIL SELENIUM: PERLU VERIFIKASI SCREENSHOT")
        else:
            print("Kategori Kuliner tidak terdeteksi.")

except TimeoutException:
    print("HASIL SELENIUM: BLOCKED / TIMEOUT")

except Exception as error:
    print("HASIL SELENIUM: ERROR")
    print(error)

finally:
    try:
        driver.save_screenshot(str(SCREENSHOT_PATH))
        print("Evidence tersimpan:", SCREENSHOT_PATH)
    except Exception as error:
        print("Gagal menyimpan screenshot:", error)

    input("Tekan ENTER untuk menutup Chrome...")
    driver.quit()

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

SCREENSHOT_PATH = EVIDENCE_DIR / "TC-PUB-008_selenium_01.png"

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

    print("Membuka halaman UMKM.")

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

    # Buka detail toko.
    links = driver.find_elements(By.CSS_SELECTOR, "a[href*='/umkm/']")
    detail_link = None

    for link in links:
        if link.is_displayed() and "ayyana dessert" in link.text.lower():
            detail_link = link
            break

    if detail_link is None:
        print("Toko Ayyana Dessert tidak ditemukan.")
        print("HASIL SELENIUM: PERLU PEMERIKSAAN")
    else:
        detail_link.click()
        time.sleep(4)

        # Cari bagian produk dan tombol Mau Ini.
        body_text = driver.find_element(By.TAG_NAME, "body").text.lower()

        product_buttons = driver.find_elements(
            By.XPATH,
            "//*[self::button or self::a][contains("
            "translate(normalize-space(.), "
            "'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), "
            "'mau ini')]"
        )

        visible_buttons = [
            button for button in product_buttons
            if button.is_displayed()
        ]

        images = driver.find_elements(By.TAG_NAME, "img")
        visible_images = [
            img for img in images
            if img.is_displayed()
            and img.get_attribute("src")
        ]

        checks = {
            "Nama atau informasi produk": "produk" in body_text,
            "Foto produk": len(visible_images) > 0,
            "Tombol Mau Ini": len(visible_buttons) > 0
        }

        print("\nHasil pemeriksaan:")
        for name, result in checks.items():
            print(name, ":", "DITEMUKAN" if result else "TIDAK DITEMUKAN")

        print("Jumlah gambar terlihat:", len(visible_images))
        print("Jumlah tombol Mau Ini:", len(visible_buttons))

        if all(checks.values()):
            print("\nHASIL SELENIUM: PERLU VERIFIKASI HARGA DAN NAMA PRODUK")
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

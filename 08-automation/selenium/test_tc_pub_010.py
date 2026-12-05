from pathlib import Path
from urllib.parse import unquote
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException
import time

PROJECT_DIR = Path(__file__).resolve().parents[2]
EVIDENCE_DIR = PROJECT_DIR / "03-test-evidence" / "selenium" / "public"
EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)

SCREENSHOT_PATH = EVIDENCE_DIR / "TC-PUB-010_selenium_01.png"

driver = None

try:
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 20)

    # 1. Buka halaman UMKM
    url = "https" + "://" + "gapuraapp.com" + "/umkm"
    driver.get(url)

    # 2. Cari toko Ayyana Dessert
    search = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'input[placeholder="Produk / nama toko..."]')
        )
    )
    search.clear()
    search.send_keys("Ayyana Dessert")
    search.send_keys(Keys.ENTER)

    # 3. Buka halaman toko Ayyana Dessert
    store_link = wait.until(
        EC.element_to_be_clickable((
            By.XPATH,
            "//a[contains(translate(normalize-space(.),"
            "'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),"
            "'ayyana dessert')]"
        ))
    )
    store_link.click()

    # 4. Cari produk Sumpia Abon Sapi
    product = wait.until(
        EC.presence_of_element_located((
            By.XPATH,
            "//*[contains(translate(normalize-space(.),"
            "'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),"
            "'sumpia abon sapi')]"
        ))
    )

    # Klik elemen produk atau tautan/tombol pembungkusnya
    driver.execute_script("""
        const el = arguments[0];
        const clickable = el.closest('a, button');
        (clickable || el).click();
    """, product)

    # 5. Tunggu tombol Pesan Sekarang
    order_button = wait.until(
        EC.element_to_be_clickable((
            By.XPATH,
            "//*[self::a or self::button]"
            "[contains(translate(normalize-space(.),"
            "'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),"
            "'pesan sekarang')]"
        ))
    )

    original_handles = driver.window_handles

    # 6. Klik Pesan Sekarang
    order_button.click()

    # 7. Tunggu redirect ke WhatsApp, baik tab baru maupun tab yang sama
    def find_whatsapp_tab(browser):
        for handle in browser.window_handles:
            browser.switch_to.window(handle)
            if "api.whatsapp.com/send" in browser.current_url:
                return True
        return False

    wait.until(find_whatsapp_tab)

    current_url = driver.current_url
    decoded_url = unquote(current_url).lower()

    print("\nURL setelah klik:", current_url)

    if "api.whatsapp.com/send" in current_url:
        print("HASIL: PASS - Browser diarahkan ke halaman WhatsApp.")

        if "ayyana" in decoded_url:
            print("Info: Nama toko terdeteksi pada URL.")
        if "sumpia" in decoded_url:
            print("Info: Nama produk terdeteksi pada URL.")
        if "rp" in decoded_url:
            print("Info: Teks harga kemungkinan terdapat pada URL.")

        print("Catatan: Pesan tidak dikirim.")
    else:
        print("HASIL: FAIL - URL WhatsApp tidak ditemukan.")

except TimeoutException:
    print("HASIL: PERLU PEMERIKSAAN - Elemen atau redirect tidak ditemukan dalam batas waktu.")

except WebDriverException as error:
    print("HASIL: BLOCKED - Terjadi masalah pada browser:")
    print(error)

except Exception as error:
    print("HASIL: PERLU PEMERIKSAAN -")
    print(error)

finally:
    if driver is not None:
        try:
            driver.save_screenshot(str(SCREENSHOT_PATH))
            print("\nScreenshot tersimpan:", SCREENSHOT_PATH)
        except Exception as error:
            print("Gagal menyimpan screenshot:", error)

        input("\nTekan ENTER untuk menutup Chrome...")
        driver.quit()

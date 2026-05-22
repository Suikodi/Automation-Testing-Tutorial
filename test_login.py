from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def test_login_success():
    driver = webdriver.Chrome()

    driver.get("https://the-internet.herokuapp.com/login")
    driver.maximize_window()

    # input username
    driver.find_element(By.ID, "username").send_keys("tomsmith")

    # input password
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")

    # klik login
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    time.sleep(2)

    # validasi login berhasil
    success_message = driver.find_element(By.ID, "flash").text

    assert "You logged into a secure area!" in success_message

    print("TEST LOGIN SUCCESS BERHASIL")

    time.sleep(2)
    driver.quit()


def test_login_failed():
    driver = webdriver.Chrome()

    driver.get("https://the-internet.herokuapp.com/login")
    driver.maximize_window()

    # input username benar
    driver.find_element(By.ID, "username").send_keys("tomsmith")

    # input password salah
    driver.find_element(By.ID, "password").send_keys("passwordSalah")

    # klik login
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    time.sleep(2)

    # validasi login gagal
    error_message = driver.find_element(By.ID, "flash").text

    assert "Your password is invalid!" in error_message

    print("TEST LOGIN FAILED BERHASIL")

    time.sleep(2)
    driver.quit()
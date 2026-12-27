"""Первый UI-автотест: вход на локальный учебный портал."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

VALID_USERNAME = "student"
VALID_PASSWORD = "Password123!"


def open_login_page(driver, base_url):
    driver.get(base_url)
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "username"))
    )


def login(driver, base_url, username, password):
    open_login_page(driver, base_url)
    driver.find_element(By.ID, "username").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()


def test_successful_login(driver, base_url):
    """Валидные credentials открывают личный кабинет и кнопку «Выйти»."""
    login(driver, base_url, VALID_USERNAME, VALID_PASSWORD)

    wait = WebDriverWait(driver, 10)
    logout_button = wait.until(
        EC.visibility_of_element_located((By.ID, "logout-button"))
    )

    assert logout_button.text.strip() == "Выйти"
    assert "Анна Нагорнова" in driver.find_element(By.ID, "user-name").text
    assert driver.find_element(By.ID, "login-card").get_attribute("hidden") is not None
    assert driver.title == "Вход — Учебный портал"


def test_login_with_invalid_password(driver, base_url):
    """Неверный пароль показывает сообщение об ошибке и не пускает в кабинет."""
    login(driver, base_url, VALID_USERNAME, "wrong-password")

    wait = WebDriverWait(driver, 10)
    error = wait.until(EC.visibility_of_element_located((By.ID, "error-message")))

    assert error.text.strip() == "Неверный логин или пароль"
    assert driver.find_element(By.ID, "dashboard").get_attribute("hidden") is not None


def test_logout_returns_to_login_form(driver, base_url):
    """После выхода форма входа снова доступна, а кабинет скрыт."""
    login(driver, base_url, VALID_USERNAME, VALID_PASSWORD)

    wait = WebDriverWait(driver, 10)
    wait.until(EC.element_to_be_clickable((By.ID, "logout-button"))).click()
    wait.until(EC.visibility_of_element_located((By.ID, "username")))

    assert driver.find_element(By.ID, "dashboard").get_attribute("hidden") is not None
    assert driver.find_element(By.ID, "username").is_displayed()

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from ..locators import LoginLocators
from ..user_data import UserData

class TestLogin:
    
    def test_successful_login(self, driver):
        email = UserData.USER["email"]
        password = UserData.USER["password"]

        driver.find_element(*LoginLocators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(LoginLocators.EMAIL_INPUT)
        )
        driver.find_element(*LoginLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*LoginLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginLocators.SUBMIT_BUTTON).click()


        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LoginLocators.USER_AVATAR))
        assert "User" in driver.find_element(*LoginLocators.USER_NAME).text
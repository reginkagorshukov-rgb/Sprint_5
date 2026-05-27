from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from ..locators import LoginLocators


class TestLogin:
    
    def test_successful_login(self, driver):
        email = "gorshukov@mail.ru"
        password = "123"

        driver.find_element(*LoginLocators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(LoginLocators.EMAIL_INPUT)
        )
        driver.find_element(*LoginLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*LoginLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginLocators.SUBMIT_BUTTON).click()
        
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(LoginLocators.POST_AD_BUTTON)
        )
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(LoginLocators.USER_AVATAR)
        )

        avatar = driver.find_element(*LoginLocators.USER_AVATAR)
        user_name = driver.find_element(*LoginLocators.USER_NAME)
        
        assert avatar.is_displayed()
        assert user_name.is_displayed()
        assert "User" in user_name.text
import pytest
import allure
from pages.login_page import LoginPage

@allure.feature("Zen Portal Login")
@allure.story("Successful Login")
def test_successful_login(driver):
    login_page = LoginPage(driver)
    login_page.enter_username("kandilinmagesh@gmail.com")
    login_page.enter_password("Magesh@123")
    login_page.click_login()
    assert login_page.is_login_successful()
    login_page.logout()

@allure.feature("Zen Portal Login")
@allure.story("Unsuccessful Login")
def test_unsuccessful_login(driver):
    login_page = LoginPage(driver)
    login_page.enter_username("Magesh@gmail.com")
    login_page.enter_password("Mag123")
    login_page.click_login()
    assert not login_page.is_login_successful()

@allure.feature("Zen Portal Validation")
@allure.story("Validate Username Input")
def test_username_input(driver):
    login_page = LoginPage(driver)
    login_page.enter_username("TestUser")
    assert driver.find_element(*login_page.username_input).get_attribute("value") == "TestUser"

@allure.feature("Zen Portal Validation")
@allure.story("Validate Password Input")
def test_password_input(driver):
    login_page = LoginPage(driver)
    login_page.enter_password("TestPass")
    assert driver.find_element(*login_page.password_input).get_attribute("value") == "TestPass"

@allure.feature("Zen Portal Validation")
@allure.story("Validate Submit Button")
def test_submit_button(driver):
    login_page = LoginPage(driver)
    assert driver.find_element(*login_page.login_button).is_enabled()

@allure.feature("Zen Portal Logout")
@allure.story("Validate Logout Button")
def test_logout_button(driver):
    login_page = LoginPage(driver)
    login_page.enter_username("kandilinmagesh@gmail.com")
    login_page.enter_password("Magesh@123")
    login_page.click_login()
    assert login_page.is_login_successful()
    login_page.logout()

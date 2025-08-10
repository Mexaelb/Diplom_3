from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def navigate(self, url):
        self.driver.get(url)

    def find_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(expected_conditions.visibility_of_element_located(locator))

    def click_element(self, locator):
        element = self.wait_for_element_to_be_clickable(locator)
        element.click()

    def wait_for_element_to_be_clickable(self, locator):
        return self.wait.until(expected_conditions.element_to_be_clickable(locator))

    def scroll_to_element(self, locator, timeout=5):
        element = self.find_element(locator, timeout)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def get_text(self, locator, timeout=10):
        return self.find_element(locator, timeout).text

    def switch_tab(self):
        self.driver.switch_to.window(self.driver.window_handles[1])

    def wait_for_element_visible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(expected_conditions.visibility_of_element_located(locator))

    def get_current_url(self):
        return self.driver.current_url

    def enter_text(self, locator, text, timeout=10):
        self.find_element(locator, timeout).send_keys(text)

    def get_attribute(self, locator, timeout=10):
        return self.find_element(locator, timeout).get_attribute('value')

    def get_attribute_alt(self, locator, timeout=10):
        return self.find_element(locator, timeout).get_attribute('alt')

    def get_attribute_href(self, locator, timeout=10):
        return self.find_element(locator, timeout).get_attribute('href')

    def drag_and_drop(self, source_locator, target_locator):
        source = self.wait_for_element_visible(source_locator)
        target = self.wait_for_element_visible(target_locator)
        ActionChains(self.driver).drag_and_drop(source, target).perform()
        return self

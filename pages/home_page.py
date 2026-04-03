from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class HomePage(BasePage):
    URL = "https://useinsider.com/"

    WE_ARE_HIRING = (By.XPATH, "//a[contains(text(),\"We're hiring\")]")

    def open(self):
        self.driver.get(self.URL)

    def is_home_page(self):
        return "Insider" in self.title

    def click_we_are_hiring(self):
        link = self.find(self.WE_ARE_HIRING)
        self.scroll_to(link)
        self.js_click(link)

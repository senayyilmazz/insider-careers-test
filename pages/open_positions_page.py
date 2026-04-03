import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from pages.base_page import BasePage


class OpenPositionsPage(BasePage):
    # Lever filter bar — buttons ordered: Location Type, Location, Team, Work Type
    FILTER_BUTTONS = (By.CSS_SELECTOR, "div.filter-button")
    FILTER_OPTION = "//a[contains(@class,'category-link') and text()='{value}']"

    # Lever cookie dismiss
    LEVER_COOKIE_DISMISS = (
        By.XPATH,
        "//a[contains(@class,'dismiss') or contains(text(),'Dismiss')]",
    )

    # Job postings
    POSTING = (By.CSS_SELECTOR, "div.posting")
    POSTING_TITLE = (By.CSS_SELECTOR, "h5[data-qa='posting-name']")
    POSTING_CATEGORIES = (By.CSS_SELECTOR, ".posting-categories")
    POSTING_APPLY = (By.CSS_SELECTOR, ".posting-apply a")

    # Filter button indices
    _LOCATION_IDX = 1
    _TEAM_IDX = 2

    def dismiss_lever_cookies(self):
        try:
            btn = WebDriverWait(self.driver, 3).until(
                EC.element_to_be_clickable(self.LEVER_COOKIE_DISMISS)
            )
            btn.click()
        except TimeoutException:
            pass

    def _click_filter_by_index(self, index):
        buttons = self.find_all(self.FILTER_BUTTONS)
        btn = buttons[index]
        self.scroll_to(btn)
        btn.click()
        time.sleep(0.5)

    def _select_option(self, value):
        option_xpath = self.FILTER_OPTION.format(value=value)
        self.click((By.XPATH, option_xpath))
        time.sleep(2)

    def filter_by_location(self, location):
        self._click_filter_by_index(self._LOCATION_IDX)
        self._select_option(location)

    def filter_by_team(self, team):
        self._click_filter_by_index(self._TEAM_IDX)
        self._select_option(team)

    def get_job_listings(self):
        self.wait.until(EC.presence_of_all_elements_located(self.POSTING))
        return self.driver.find_elements(*self.POSTING)

    def verify_all_positions_match_team(self, expected_team):
        listings = self.get_job_listings()
        for listing in listings:
            categories = listing.find_element(*self.POSTING_CATEGORIES).text
            title = listing.find_element(*self.POSTING_TITLE).text
            match = (
                expected_team.lower() in categories.lower()
                or expected_team.lower() in title.lower()
            )
            assert match, (
                f"Position '{title}' categories '{categories}' "
                f"does not contain '{expected_team}'"
            )

    def verify_all_positions_match_location(self, expected_location):
        listings = self.get_job_listings()
        for listing in listings:
            categories = listing.find_element(*self.POSTING_CATEGORIES).text
            assert expected_location.lower() in categories.lower(), (
                f"Categories '{categories}' "
                f"does not contain '{expected_location}'"
            )

    def click_first_apply(self):
        listings = self.get_job_listings()
        apply_btn = listings[0].find_element(*self.POSTING_APPLY)
        self.scroll_to(apply_btn)
        apply_btn.click()

    def is_lever_application_form(self):
        return "lever.co" in self.current_url

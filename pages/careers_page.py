import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CareersPage(BasePage):
    EXPLORE_OPEN_ROLES = (
        By.XPATH,
        "//h2[contains(text(),'Explore open roles')]",
    )
    TEAM_CARD = "//div[@data-department='{team}']"
    TEAM_CARD_LINK = (
        "//div[@data-department='{team}']"
        "//a[contains(@class,'insiderone-icon-cards-grid-item-btn')]"
    )
    SEE_ALL_TEAMS = (
        By.XPATH,
        "//a[contains(text(),'See all teams')]",
    )

    def is_careers_page(self):
        return "/careers" in self.current_url

    def has_explore_open_roles(self):
        return self.find(self.EXPLORE_OPEN_ROLES).is_displayed()

    def click_explore_open_roles(self):
        heading = self.find(self.EXPLORE_OPEN_ROLES)
        self.scroll_to(heading)
        time.sleep(1)

    def click_team_open_positions(self, team_name):
        # Expand all teams if "See all teams" button exists
        try:
            see_all = WebDriverWait(self.driver, 3).until(
                EC.element_to_be_clickable(self.SEE_ALL_TEAMS)
            )
            self.scroll_to(see_all)
            self.js_click(see_all)
            time.sleep(2)
        except Exception:
            pass

        xpath = self.TEAM_CARD_LINK.format(team=team_name)
        locator = (By.XPATH, xpath)
        element = self.find(locator)
        self.scroll_to(element)

        # Wait for Lever link to load (href changes from # to lever.co URL)
        href = element.get_attribute("href")
        if "lever.co" in href:
            self.js_click(element)
        else:
            # Links load asynchronously; wait and retry
            for _ in range(10):
                time.sleep(1)
                href = element.get_attribute("href")
                if "lever.co" in href:
                    break

            if "lever.co" in href:
                self.js_click(element)
            else:
                # Fallback: navigate directly to Lever with team filter
                team_param = team_name.replace(" ", "%20")
                self.driver.get(
                    f"https://jobs.lever.co/insiderone?team={team_param}"
                )

        self.wait_for_url_contains("lever.co")

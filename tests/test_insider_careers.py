from pages.home_page import HomePage
from pages.careers_page import CareersPage
from pages.open_positions_page import OpenPositionsPage


class TestInsiderCareers:

    def test_careers_page_and_job_application_flow(self, driver):
        # Step 1: Open Insider homepage and verify
        home = HomePage(driver)
        home.open()
        home.accept_cookies()
        assert home.is_home_page(), (
            f"Expected 'Insider' in title, got: '{home.title}'"
        )

        # Step 2: Click "We're hiring" and verify Careers page
        home.click_we_are_hiring()
        careers = CareersPage(driver)
        assert careers.is_careers_page(), (
            f"Expected '/careers' in URL, got: '{careers.current_url}'"
        )
        assert careers.has_explore_open_roles(), (
            "'Explore open roles' section not found on Careers page"
        )

        # Step 3: Click "Explore open roles", then Software Development positions
        careers.click_explore_open_roles()
        careers.click_team_open_positions("Software Development")

        # Step 4: Filter by Location and Team on Lever jobs page
        positions = OpenPositionsPage(driver)
        positions.dismiss_lever_cookies()
        positions.filter_by_location("Istanbul, Turkiye")
        positions.filter_by_team("Quality Assurance")

        # Step 5: Verify job listings exist and match filters
        listings = positions.get_job_listings()
        assert len(listings) > 0, "No job listings found after filtering"
        positions.verify_all_positions_match_team("Quality Assurance")
        positions.verify_all_positions_match_location("Istanbul, Turkiye")

        # Step 6: Click Apply and verify Lever application form
        positions.click_first_apply()
        assert positions.is_lever_application_form(), (
            f"Expected 'lever.co' in URL, got: '{positions.current_url}'"
        )

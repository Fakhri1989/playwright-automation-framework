# ==========================================
# FILE: pages/login_page.py
# ==========================================
from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_input = page.locator("[data-test='username']")
        self.password_input = page.locator("[data-test='password']")
        self.login_button = page.locator("[data-test='login-button']")

    def login(self, username, password):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

# ==========================================
# 🧠 INSTRUCTOR NOTES: 
# ==========================================
# Remind students that POM files NEVER contain assertions (expect).
# They only contain Locators (in __init__) and Actions (methods).
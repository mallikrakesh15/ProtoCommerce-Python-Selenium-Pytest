import os
from datetime import datetime
import base64

import allure
import pytest
from pytest_html import extras
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chromium.options import ChromiumOptions
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager


def pytest_addoption(parser):
    parser.addoption("--browser_name", action="store", default="chrome", help="Browser Selection")


@pytest.fixture()
def browserInstances(request):
    global driver
    browser_name = request.config.getoption("browser_name")
    if browser_name == "chrome":
        # service_obj = ChromeService(r'drivers\chromedriver.exe')
        service_obj = ChromeService(ChromeDriverManager().install())
        options = ChromiumOptions()
        prefs = {"credentials_enable_service": False, "profile.password_manager_enabled": False,
                 "profile.password_manager_leak_detection": False}
        options.add_experimental_option("prefs", prefs)
        driver = webdriver.Chrome(service=service_obj,options=options)
    elif browser_name == "firefox":
        # service_obj = FirefoxService(r'drivers\geckodriver.exe')
        service_obj = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service_obj)
    elif browser_name == "edge":
        # service_obj = EdgeService(r'drivers\msedgedriver.exe')
        service_obj = EdgeService(EdgeChromiumDriverManager().install())
        driver = webdriver.Edge(service=service_obj)
    driver.maximize_window()
    driver.implicitly_wait(5)
    yield driver
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call":
        driver = item.funcargs.get("browserInstances", None)

        if report.failed and driver:

            reports_dir = os.path.join(os.getcwd(), "reports")
            os.makedirs(reports_dir, exist_ok=True)

            screenshot_dir = os.path.join(os.getcwd(), "screenshots")
            os.makedirs(screenshot_dir, exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            file_name = f"{item.name}_{timestamp}.png"
            file_path = os.path.join(screenshot_dir, file_name)
            driver.save_screenshot(file_path)

            # Attach screenshot to HTML report

            with open(file_path, "rb") as image_file:
                encoded = base64.b64encode(image_file.read()).decode()
            extra = getattr(report, "extra", [])
            extra.append(extras.image(encoded, mime_type="image/png"))
            allure.attach.file(file_path,name=file_name,attachment_type=allure.attachment_type.PNG)
            report.extra = extra
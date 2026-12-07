import json
import os
import re

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait


def test_create_and_follow_short_link():
    home = "http://localhost:8000"
    destination = f"{home}/healthz"
    options = webdriver.ChromeOptions()
    if os.environ.get("SHOW_BROWSER") != "1":
        options.add_argument("--headless=new")

    with webdriver.Chrome(options=options) as browser:
        wait = WebDriverWait(browser, 10)
        browser.get(home)
        browser.find_element(By.ID, "url").send_keys(destination)
        browser.find_element(By.CSS_SELECTOR, "#form button").click()

        link = wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR, "#result a")))
        assert re.fullmatch(rf"{re.escape(home)}/[A-Za-z0-9_-]{{8}}", link.text)
        assert link.get_attribute("href") == link.text
        link.click()

        wait.until(ec.url_to_be(destination))
        assert json.loads(browser.find_element(By.TAG_NAME, "pre").text) == {"status": "ok"}

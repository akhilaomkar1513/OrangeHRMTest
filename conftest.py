import pytest

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

from config.config_reader import ConfigReader
@pytest.fixture
def driver():
 d=webdriver.Chrome(service=Service(ChromeDriverManager().install()));
 d.maximize_window()
 d.get(ConfigReader.get('base_url'))
 WebDriverWait(d, 20).until(
        EC.visibility_of_element_located((By.NAME, "username"))
    )

 yield d
 d.quit()
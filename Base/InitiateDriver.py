from selenium.webdriver import Firefox,Edge,Chrome
from Library.ConfigReader import configRead

def startBrowser():
    global driver
    if configRead('Details','browser')=='Firefox':
        driver=Firefox()
    elif configRead('Details','browser')=='Edge':
        driver=Edge()
    else:
        driver=Chrome()
    driver.get(configRead('Details','APP_URL'))
    driver.maximize_window()
    return driver

def closeBrowser():
    driver.close()
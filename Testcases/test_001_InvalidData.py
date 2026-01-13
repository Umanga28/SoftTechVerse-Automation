from Base.InitiateDriver import startBrowser, closeBrowser
from Library.ConfigReader import ElementsRead

def test_InvalidLogin():
    driver=startBrowser()
    driver.find_element("name",ElementsRead("Login","username")).send_keys("user")
    driver.find_element("name",ElementsRead("Login","password")).send_keys("admin@12345")
    driver.find_element("xpath", ElementsRead("Login", "loginButton")).click()
    closeBrowser()


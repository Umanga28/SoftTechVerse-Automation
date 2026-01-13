from Base.InitiateDriver import startBrowser, closeBrowser
from Library.ConfigReader import ElementsRead

def test_ValidLogin():
    driver=startBrowser()
    driver.find_element("name",ElementsRead("Login","username")).send_keys("abcd")
    driver.find_element("name",ElementsRead("Login","password")).send_keys("12345678")
    driver.find_element("xpath", ElementsRead("Login", "loginButton")).click()
    closeBrowser()


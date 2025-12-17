from pages.pageLogin import PageLogin

def test_login_success(driver, base_url, credentials):
    PageLogin(driver).open(base_url).login(credentials["username"], credentials["password"])
from bases.base_page import Basepage

class Loginpage(Basepage):

    def __init__(self, driver):
        self.driver = driver
        self.shurukuang="//*[@id='kw1']"

        self.dianji_xpath="//*[@id='s-top-left']/div/a"

    def shuru(self, text):
        ele = self.find_ele(self.shurukuang, text)

    def dianji(self):
        ele = self.find_ele_click(self.dianji_xpath)


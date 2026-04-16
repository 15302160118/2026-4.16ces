import logging
import time
import os
import allure
from selenium.webdriver.common.by import By

FILES_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files")
if not os.path.exists(FILES_DIR):
    os.makedirs(FILES_DIR)

class Basepage():
    #这行代码是获取当前模块的日志记录器，让你的项目每个文件都能独立打印日志，方便排查问题
    log=logging.getLogger(__name__)
    # 创建一个init方法用于把driver传递进来
    def __init__(self, driver):
        self.driver = driver

    def find_ele(self, xpath, text):
        try:
            time.sleep(3)
            ele = self.driver.find_element(By.XPATH, xpath).send_keys(text)
            self.log.info("元素定位成功"+xpath+"")
            return ele
        except Exception as e:
            self.log.error("元素定位失败" + xpath + "")
            print("元素定位失败" + xpath + str(e))
            try:
                error_img_path = os.path.join(FILES_DIR, str(int(time.time())) + ".png")
                self.driver.save_screenshot(error_img_path)
                with open(error_img_path, "rb") as f:
                    stream = f.read()
                    allure.attach(body=stream, name="错误截图", attachment_type=allure.attachment_type.PNG)
            except Exception as screenshot_error:
                print("截图失败: " + str(screenshot_error))
            return None

    def find_ele_click(self,xpath):
        try:
            time.sleep(3)
            ele = self.driver.find_element(By.XPATH,xpath).click()
            return ele
        except Exception as e:
            print("元素定位失败" + xpath + str(e))
            return None
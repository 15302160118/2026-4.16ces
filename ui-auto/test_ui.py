import sys
import os
import time

import allure

# 添加项目根目录到 Python 搜索路径
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
from commons.excel_utils import read_excel_to_list
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.select import Select
from bases.base_page import Basepage
from page.lo_page import Loginpage
import pandas

@allure.epic("项目名称")

#一般这种参数化循环的，只用于多参数传入，一excel一个循环用例，title用例名称可以读excel里面的数据
@pytest.mark.parametrize("caseinfo", read_excel_to_list(r"D:\pycharm\ui-auto\ui-auto\data.xlsx", "Sheet1"))
def test_1(openwin,caseinfo):
    allure.dynamic.feature("模块名称")
    allure.dynamic.story("页面名称")
    # allure.dynamic.title("用例名称")
    Loginpage(openwin).shuru(caseinfo["data1"])
    Loginpage(openwin).dianji()


    # driver.find_element(By.XPATH,"//*[@id='topColumn']/div/div[2]/div[1]/div/div").click()
    # ele = driver.find_element(By.XPATH,"//*[@id='topColumn']/div/div[2]/div[2]/div[2]/select")
    # sel = Select(ele)
    #   # 索引从0开始，选择第二个选项
    # sel.select_by_index(2)

#
# if __name__== '__main__':
#     pytest.main([__file__, "-v"])

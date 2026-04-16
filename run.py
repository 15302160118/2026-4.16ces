import pytest
import time
import os
ALLURE_PATH = r"D:\python\allure-2.38.1\bin\allure.bat"

if __name__ =='__main__':
    pytest.main(["-vs", "--alluredir=./temps", "--clean-alluredir"])
    time.sleep(3)
    os.system(f"{ALLURE_PATH} generate ./temps -o ./reports --clean")

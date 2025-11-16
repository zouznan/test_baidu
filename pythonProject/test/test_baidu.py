import logging
import pytest
import re
import os
import allure
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from util.config import Config
from util.log import logger
from util.config_excel_path import Excel_Config


@allure.feature('百度模块')
class TestBaiDu:
    URL = Config().get_yaml_data('URL')
    result_data = Excel_Config().get_excel_data()
    # ceshi_path = '../data/test_data.xlsx'
    # ceshi_data = ExcelReader(ceshi_path).get_excel_data
    # result_data = str(ceshi_data)
    # CPU = re.findall("'CPU': '([^']*)'", result_data)
    # zhuban = re.findall("'主板': '([^']*)'", result_data)
    # neicun = re.findall("'内存': '([^']*)'", result_data)
    search_box = (By.ID, 'chat-textarea')
    search_btn = (By.ID, 'chat-submit-button')
    result_log_data = (By.XPATH,"//div[@class='toplist1-tr_1MWDu']//a")

    def setup_method(self):

        self.driver = webdriver.Chrome()
        self.driver.get(self.URL)
        self.driver.maximize_window()
    def teardown_method(self):
        self.driver.quit()
    # tiqu_data = []
    # for i in ceshi_data:
    #     tiqu_data.append(i.values())
    # result = list(tiqu_data[0])
    # data_str = ','.join(result)
    # data_split = data_str.split(',')


    @allure.story('test_baidu_login_01')
    @allure.title('百度登录')
    @pytest.mark.parametrize('data_val', result_data[0])
    def test_baidu_01(self,data_val):
        self.driver.find_element(*self.search_box).send_keys(f'{data_val}')
        sleep(1)
        self.driver.find_element(*self.search_btn).click()
        sleep(1)
        result_data = self.driver.find_elements(*self.result_log_data)
        for index,values in enumerate(result_data,1):
            logger.info(f'{index},{values.get_attribute('title')}')
                # print(f'{index},{values.get_attribute('title')}')
        self.driver.quit()
    # @pytest.mark.parametrize('data_val', zhuban)
    # def test_baidu_02(self,data_val):
    #
    #     self.driver.find_element(*self.search_box).send_keys(f'{data_val}')
    #     sleep(1)
    #     self.driver.find_element(*self.search_btn).click()
    #     sleep(1)
    #     result_data = self.driver.find_elements(*self.result_log_data)
    #     for index,values in enumerate(result_data,1):
    #         logger.info(f'{index},{values.get_attribute('title')}')
    #             # print(f'{index},{values.get_attribute('title')}')
    #     self.driver.quit()
    # @pytest.mark.parametrize('data_val', neicun)
    # def test_baidu_03(self,data_val):
    #
    #     self.driver.find_element(*self.search_box).send_keys(f'{data_val}')
    #     sleep(1)
    #     self.driver.find_element(*self.search_btn).click()
    #     sleep(1)
    #     result_data = self.driver.find_elements(*self.result_log_data)
    #     for index,values in enumerate(result_data,1):
    #         logger.info(f'{index},{values.get_attribute('title')}')
    #             # print(f'{index},{values.get_attribute('title')}')
    #     self.driver.quit()

    # def test_baidu_02(self):
    #     print(self.ceshi_path)
    #     search_box = self.driver.find_element(By.ID,'chat-textarea')
    #     search_btn = self.driver.find_element(By.ID,'chat-submit-button')
    #     search_box.send_keys('python selenuim')
    #     sleep(1)
    #     search_btn.click()
    #     sleep(1)
    #     result_data = self.driver.find_elements(By.XPATH,"//div[@class='toplist1-tr_1MWDu']//a")
    #     for index,values in enumerate(result_data,1):
    #         logger.info(f'{index},{values.get_attribute('title')}')
    #         # print(f'{index},{values.get_attribute('title')}')

# if __name__ == '__main__':
#     pytest.main()
#     os.system("allure generate .././temps -o .././report --clean")
# #     pytest.main(['vs','-k','test_baidu.py'])

# 运行pytest测试框架的主函数
# if __name__ == '__main__':
#     pytest.main()
# #     # 调用allure生成报告
#     os.system("allure generate .././temps -o ./report --clean")

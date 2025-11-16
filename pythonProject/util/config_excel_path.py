import os
from util.file_reader import ExcelReader
import re

Base_Path,Base_Dir = os.path.split(os.path.dirname(__file__))
EXCEL_FILE_PATH = os.path.join(Base_Path,'data','test_data.xlsx')
# print(f'路径：{EXCEL_FILE_PATH}')

class Excel_Config:
    def __init__(self,cofig = EXCEL_FILE_PATH):
        self.config = ExcelReader(cofig).read_excel_data()
    # def get_excel(self):
    #     ceshi_data = ExcelReader(EXCEL_FILE_PATH).read_excel_data()
    #     result_data = str(ceshi_data)
    #     # CPU = re.findall("'CPU': '([^']*)'", result_data)
    #     # zhuban = re.findall("'主板': '([^']*)'", result_data)
    #     # neicun = re.findall("'内存': '([^']*)'", result_data)
    #     # print(result_data)
    #     return result_data

    def get_excel_data(self):
        print(self.config[0])
        return self.config
        # _test_data = []
        # headers = []
        # # 读取标题行
        # for col in range(1,self.sheet.max_column+1):
        #     headers.append(self.sheet.cell(row=1,column=col).value)
        # # 读取数据行
        # for row in range(2,self.sheet.max_row+1):
        #     datas = {}
        #     for col in range(1,self.sheet.max_column+1):
        #         datas_index = headers[col-1]
        #         datas_values = self.sheet.cell(row=row,column=col).value
        #         datas[datas_index] = datas_values
        #     _test_data.append(datas)
        # # print(_test_data)
        # return _test_data


testss = Excel_Config().get_excel_data()
# print(testss)
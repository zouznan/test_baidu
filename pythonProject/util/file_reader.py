import os

import openpyxl
import yaml
Base_Path,Base_Dir = os.path.split(os.path.dirname(__file__))
EXCEL_FILE_PATH = os.path.join(Base_Path,'data','test_data.xlsx')
print(EXCEL_FILE_PATH)
class ReadYaml:
    def __init__(self,yaml_path):
        if os.path.exists(yaml_path):
            self.yaml_path = yaml_path
        else:
            raise FileNotFoundError('未找到yaml文件，请检查！！！')
        self._data = None
    @property
    def read_yaml_data(self):
        if not self._data:
            with open(self.yaml_path, 'rb') as f:
                self._data = list(yaml.safe_load_all(f))
        return self._data

class ExcelReader:
    """
    读取Excel中的内容，返回的数据是list
    """
    Base_Path, Base_Dir = os.path.split(os.path.dirname(__file__))
    EXCEL_FILE_PATH = os.path.join(Base_Path, 'data', 'test_data.xlsx')
    def __init__(self, excel_path=EXCEL_FILE_PATH):
        if os.path.exists(excel_path):
            print('能找到Excel文件')
            self.excel_path = excel_path
        else:
            print('未找到')
            raise FileNotFoundError('未找到excel文件，请检查！！！')
        self._excel_data = None

    def read_excel_data(self, sheet_name=None):
        """读取Excel数据并返回列表"""
        if not self._excel_data:
            workbook = openpyxl.load_workbook(self.excel_path)

            # 选择工作表
            if sheet_name:
                sheet = workbook[sheet_name]
            else:
                sheet = workbook.active

                # 将数据转换为列表
            self._excel_data = []
            for row in sheet.iter_rows(values_only=True):
                self._excel_data.append(row)

        # print(f"成功读取 {len(self._excel_data)} 行数据")
        return self._excel_data

    # 使用示例
    # if __name__ == "__main__":
    #     try:
    #         excel_data = ExcelReader('../data/test_data.xlsx').read_excel_data()
    #         print("Excel数据列表:")
    #         for row in excel_data:
    #             print(row)
    #     except FileNotFoundError as e:
    #         print(f"错误: {e}")

adad = ExcelReader(EXCEL_FILE_PATH).read_excel_data('test1')
print(adad)



    # @property
    # def get_excel_data(self):
    #     self.workbook = load_workbook(self.excel_path)
    #     self.sheet = self.workbook['test1']
    #     _test_data = []
    #     headers = []
    #     # 读取标题行
    #     for col in range(1,self.sheet.max_column+1):
    #         headers.append(self.sheet.cell(row=1,column=col).value)
    #     # 读取数据行
    #     for row in range(2,self.sheet.max_row+1):
    #         datas = {}
    #         for col in range(1,self.sheet.max_column+1):
    #             datas_index = headers[col-1]
    #             datas_values = self.sheet.cell(row=row,column=col).value
    #             datas[datas_index] = datas_values
    #         _test_data.append(datas)
    #     # print(_test_data)
    #     return _test_data
# ExcelReader('../data/test_data.xlsx')
# def updata_data():
#     workbook = load_workbook('../data/test_data.xlsx')
#     sheet = workbook['test1']
#     for col in range(2,sheet.max_column+1):
#         print(sheet.cell(row=2,column=col).value)

# updata_data()

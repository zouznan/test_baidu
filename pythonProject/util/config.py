import os
from util.file_reader import ReadYaml

Base_Path,Base_Dir = os.path.split(os.path.dirname(__file__))
Yaml_File_Path = os.path.join(Base_Path,'config','config.yaml')
LOG_PATH = os.path.join(Base_Path,'log/')
EXCEL_FILE_PATH = os.path.join(Base_Path,'data','test_data.xlsx')
print(f'路径：{EXCEL_FILE_PATH}')

class Config:
    def __init__(self,cofig = Yaml_File_Path):
        """
        self.config返回的是一个迭代器
        :param cofig:
        """
        self.config = ReadYaml(cofig).read_yaml_data
    def get_yaml_data(self,values,index=0):
        # print(self.config[index].get(values))
        return self.config[index].get(values)


testss = Config().get_yaml_data('log')
# print(testss['console_level'])
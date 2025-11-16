import logging
import os
from logging.handlers import TimedRotatingFileHandler
from util.config import LOG_PATH,Config
class Logger(object):
    def __init__(self, logger_name='framework'):
        self.logger = logging.getLogger(logger_name)
        logging.root.setLevel(logging.NOTSET)
        c = Config().get_yaml_data('log')
        self.log_file_name = c['file_name'] if c and c['file_name'] else 'test.log'
        self.back_count = c['backup'] if c and c['backup'] else 5
        self.console_output_level = c['console_level'] if c and c['console_level'] else 'WARNING'
        self.file_output_level = c['file_level'] if c and c['file_level'] else 'DEBUG'
        self.pattern = c['pattern'] if c and c['pattern'] else '%(asctime)s - %(name)s - %(level_name)s - %(message)s'
        self.formatter = logging.Formatter(self.pattern)

        self.path_log = os.path.join(LOG_PATH,self.log_file_name)
    def get_logger(self):
        # 避免重复日志
        if not self.logger.handlers:
            console_handler = logging.StreamHandler()
            console_handler.setLevel(self.console_output_level)
            console_handler.setFormatter(self.formatter)
            self.logger.addHandler(console_handler)

            file_handler = TimedRotatingFileHandler(
                filename=self.path_log,
                when='D',
                backupCount=self.back_count,
                interval=1,
                delay=True,
                encoding='utf-8'
            )
            file_handler.setLevel(self.file_output_level)
            file_handler.setFormatter(self.formatter)
            self.logger.addHandler(file_handler)
        return self.logger

logger = Logger().get_logger()

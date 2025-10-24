"""
日志工具模块
提供统一的日志配置和管理功能
"""
import logging
import logging.config
import os
import sys
from datetime import datetime
from typing import Optional

try:
    import yaml
    YAML_AVAILABLE = True
except ImportError:
    YAML_AVAILABLE = False


class LoggerManager:
    """日志管理器"""
    
    _instance: Optional['LoggerManager'] = None
    _initialized = False
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if not self._initialized:
            self._setup_logging()
            LoggerManager._initialized = True
    
    def _setup_logging(self):
        """设置日志配置"""
        # 确保log目录存在
        log_dir = "log"
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)
        
        # 读取日志配置
        config_file = "logging_config.yaml"
        if os.path.exists(config_file) and YAML_AVAILABLE:
            try:
                with open(config_file, 'r', encoding='utf-8') as f:
                    config = yaml.safe_load(f)
                logging.config.dictConfig(config)
            except Exception as e:
                print(f"加载日志配置失败: {e}")
                self._setup_default_logging()
        else:
            if not YAML_AVAILABLE:
                print("PyYAML未安装，使用默认日志配置")
            self._setup_default_logging()
    
    def _setup_default_logging(self):
        """设置默认日志配置"""
        # 创建格式器
        formatter = logging.Formatter(
            '%(asctime)s [%(levelname)s] %(name)s: %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        # 创建控制台处理器
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        console_handler.setFormatter(formatter)
        
        # 创建文件处理器
        file_handler = logging.FileHandler(
            'log/application.log', 
            encoding='utf-8'
        )
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(formatter)
        
        # 创建错误文件处理器
        error_handler = logging.FileHandler(
            'log/error.log', 
            encoding='utf-8'
        )
        error_handler.setLevel(logging.ERROR)
        error_handler.setFormatter(formatter)
        
        # 配置根日志器
        root_logger = logging.getLogger()
        root_logger.setLevel(logging.DEBUG)
        root_logger.addHandler(console_handler)
        root_logger.addHandler(file_handler)
        root_logger.addHandler(error_handler)
    
    def get_logger(self, name: str) -> logging.Logger:
        """获取指定名称的日志器"""
        return logging.getLogger(name)
    
    def create_session_logger(self, session_name: Optional[str] = None) -> logging.Logger:
        """创建会话日志器，每次执行使用独立的日志文件"""
        if session_name is None:
            session_name = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # 创建会话专用的日志器
        logger_name = f"session_{session_name}"
        logger = logging.getLogger(logger_name)
        
        # 如果已经配置过，直接返回
        if logger.handlers:
            return logger
        
        # 创建会话日志文件
        session_log_file = f"log/session_{session_name}.log"
        
        # 创建文件处理器
        file_handler = logging.FileHandler(session_log_file, encoding='utf-8')
        file_handler.setLevel(logging.DEBUG)
        
        # 创建格式器
        formatter = logging.Formatter(
            '%(asctime)s [%(levelname)s] %(name)s:%(lineno)d - %(funcName)s(): %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        file_handler.setFormatter(formatter)
        
        # 添加处理器到日志器
        logger.setLevel(logging.DEBUG)
        logger.addHandler(file_handler)
        logger.propagate = False  # 不传播到父日志器
        
        return logger


# 全局日志管理器实例
logger_manager = LoggerManager()


def get_logger(name: str) -> logging.Logger:
    """获取日志器的便捷函数"""
    return logger_manager.get_logger(name)


def get_session_logger(session_name: Optional[str] = None) -> logging.Logger:
    """获取会话日志器的便捷函数"""
    return logger_manager.create_session_logger(session_name)


# 预定义的日志器
user_management_logger = get_logger("user_management")
api_client_logger = get_logger("api_client")
test_logger = get_logger("tests")

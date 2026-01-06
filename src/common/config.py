import configparser
from pathlib import Path

class Config:
    """配置管理类，负责解析和提供配置文件中的各项配置"""

    def __init__(self):
        # 配置文件路径
        # current_file = Path(__file__).resolve()  # 当前文件绝对路径
        # project_root = current_file.parents[2]   # 上溯2级到项目根目录
        # data_file = project_root / 'configs' / 'config.ini'  # 组合路径
        self.config_path = Path(__file__).resolve().parents[2] / 'configs' / 'config.ini'

        # 初始化配置解析器

        # self.config = configparser.ConfigParser()
        self.config = configparser.RawConfigParser()

        self._load_config()

        # 确保所有必要的配置项存在
        self._check_configs()

    def _load_config(self):
        """加载配置文件"""
        if not self.config_path.exists():
            raise FileNotFoundError(f"配置文件不存在: {self.config_path}")
        try:
            self.config.read(self.config_path, encoding='utf-8')
        except Exception:
            raise

    def _check_configs(self):
        """检查必要的配置项是否存在"""
        required_sections = ['browser', 'test', 'log', 'report']
        for section in required_sections:
            if not self.config.has_section(section):
                raise ValueError(f"配置文件缺少必要的部分: {section}")

    # 浏览器配置读取
    def get_browser_type(self):
        """获取浏览器类型"""
        return self.config.get('browser', 'type')

    def get_browser_window_size(self):
        """获取浏览器窗口大小"""
        return self.config.get('browser', 'window_size')

    def get_browser_headless(self):
        """获取浏览器是否为无头模式"""
        return self.config.getboolean('browser', 'headless')

    # 测试配置读取
    def get_test_base_url(self):
        """获取测试的URL"""
        return self.config.get('test', 'base_url')
    def get_test_timeout(self):
        """获取测试超时时间"""
        return self.config.getfloat('test', 'timeout')

    def get_test_username(self):
        """获取测试用户名"""
        return self.config.get('test', 'username')
    def get_test_password(self):
        """获取测试密码"""
        return self.config.get('test', 'password')

    def get_test_path(self):
        """获取测试路径"""
        return self.config.get('test', 'test_path', fallback='src/tests/')

    def get_test_skip_markers(self):
        """获取跳过标记"""
        return self.config.get('test', 'skip_markers', fallback='')

    def get_test_run_only_markers(self):
        """获取仅运行标记"""
        return self.config.get('test', 'run_only_markers', fallback='')


    # 日志配置读取

    def get_log_level(self):
        """获取日志级别"""
        return self.config.get('log', 'level')
    def get_log_format(self):
        """获取日志格式"""
        return self.config.get(
            'log', 'format',
            fallback='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
    # 报告配置读取
    def get_report_generate_allure(self):
        """获取是否生成allure报告"""
        return self.config.getboolean('report', 'generate_allure')

    def get_report_generate_html(self):
        """获取是否生成html报告"""
        return self.config.getboolean('report', 'generate_html', fallback=False)

    def get_test_parallel_processes(self):
        """获取并行执行的进程数"""
        return self.config.getint('test', 'parallel_processes', fallback=1)

    def get_test_markers(self):
        """获取测试标记"""
        return self.config.get('test', 'markers', fallback='')

    def get_report_serve_allure(self):
        """获取是否启动allure服务"""
        return self.config.getboolean('report', 'serve_allure', fallback=False)

    def get_report_path(self):
        """获取报告保存路径"""
        return self.config.get('report', 'report_path', fallback='reports')

    def get_pytest_verbose(self):
        """获取pytest是否显示详细输出"""
        return self.config.getboolean('pytest', 'verbose', fallback=True)

    def get_pytest_capture(self):
        """获取pytest显示捕获的输出设置"""
        return self.config.get('pytest', 'capture', fallback='all')

    def get_pytest_durations(self):
        """获取pytest显示最慢测试数量"""
        return self.config.getint('pytest', 'durations', fallback=10)

    def get_pytest_no_warnings(self):
        """获取pytest是否显示警告"""
        return self.config.getboolean('pytest', 'no_warnings', fallback=True)

    def get_pytest_tb(self):
        """获取pytest traceback样式"""
        return self.config.get('pytest', 'tb', fallback='auto')

    def get_pytest_exitfirst(self):
        """获取pytest是否在第一个失败时退出"""
        return self.config.getboolean('pytest', 'exitfirst', fallback=False)

    def get_pytest_maxfail(self):
        """获取pytest最大失败次数"""
        return self.config.getint('pytest', 'maxfail', fallback=0)

    def get_pytest_color(self):
        """获取pytest颜色输出"""
        return self.config.get('pytest', 'color', fallback='auto')

    def get_pytest_reportchars(self):
        """获取pytest报告字符"""
        return self.config.get('pytest', 'reportchars', fallback='EWR')


config = Config()
# print(config.get_browser_type())
# print(config.get_browser_window_size())
# print(config.get_browser_headless())
#
# print(config.get_test_base_url())
# print(config.get_test_timeout())
# print(config.get_log_level())
# print(config.get_log_format())
# print(config.get_report_generate_allure())

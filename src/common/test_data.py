from pathlib import Path
from src.common.logger import logger


class TestDataManager:
    """测试数据管理类，负责解析和提供测试数据"""

    def __init__(self):
        # 获取测试数据目录路径
        self.data_path = Path(__file__).resolve().parents[2] / 'test_datas'

        # 检查并创建目录
        if not self.data_path.exists():
            self.data_path.mkdir(parents=True, exist_ok=True)  # 自动创建父目录
            raise FileNotFoundError(
                f"测试数据目录不存在: {self.data_path}\n"
                f"已自动创建空目录，请添加测试数据文件"
            )
        logger.info(f"成功加载测试数据目录: {self.data_path}")

        # 验证目录是否可访问
        if not self.data_path.is_dir():
            logger.error(f"路径不是目录: {self.data_path}")
            raise NotADirectoryError(f"路径不是目录: {self.data_path}")

    def _get_file_path(self, filename):
        """获取指定文件名的文件路径"""
        file_path = self.data_path / filename
        if not file_path.exists():
            logger.error(f"路径不存在: {file_path}")
            raise FileNotFoundError(f"测试数据文件不存在: {file_path}")
        return file_path

    def load_yaml(self, filename):
        """加载YAML格式的测试数据文件"""
        file_path = self._get_file_path(filename)
        if not file_path.exists():
            logger.error(f"路径不存在: {file_path}")
            raise FileNotFoundError(f"测试数据文件不存在: {file_path}")

        try:
            import yaml
            with open(file_path, 'r', encoding='utf-8') as f:
                data = yaml.safe_load(f)
            return data
        except Exception as e:
            logger.error(f"解析数据文件失败: {str(e)}")
            raise ValueError(f"解析YAML文件失败: {str(e)}")

    def load_json(self, filename):
        """加载JSON格式的测试数据文件"""
        file_path = self._get_file_path(filename)
        if not file_path.exists():
            logger.error(f"路径不存在: {file_path}")
            raise FileNotFoundError(f"测试数据文件不存在: {file_path}")

        try:
            import json
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            return data
        except Exception as e:
            logger.error(f"解析数据文件失败: {str(e)}")
            raise ValueError(f"解析JSON文件失败: {str(e)}")

    def load_csv(self, filename):
        """加载CSV或Excel格式的测试数据文件"""
        file_path = self._get_file_path(filename)
        if not file_path.exists():
            logger.error(f"路径不存在: {file_path}")
            raise FileNotFoundError(f"测试数据文件不存在: {file_path}")
        try:
            import pandas as pd
            df = pd.read_csv(file_path, header=0, encoding='utf-8')
            data = df.to_dict('records')
            return data
        except Exception as e:
            logger.error(f"解析数据文件失败: {str(e)}")
            raise ValueError(f"解析CSV文件失败: {str(e)}")

    def load_excel(self, filename, sheet_name=0):
        """加载Excel格式的测试数据文件"""
        file_path = self._get_file_path(filename)
        if not file_path.exists():
            logger.error(f"路径不存在: {file_path}")
            raise FileNotFoundError(f"测试数据文件不存在: {file_path}")
        try:
            import pandas as pd
            df = pd.read_excel(file_path, sheet_name=sheet_name)
            data = df.to_dict('records')
            return data
        except Exception as e:
            logger.error(f"解析数据文件失败: {str(e)}")
            raise ValueError(f"解析Excel文件失败: {str(e)}")

# a = TestData()
# print(a.load_yaml('aaa.yaml'))

    def get_test_case(self, data_file, case_id):
        """
        从测试数据中获取指定用例ID的数据
        适用于包含多个测试用例的数据集
        """
        # 根据文件扩展名判断数据格式
        if data_file.endswith('.json'):
            all_data = self.load_json(data_file)
        elif data_file.endswith('.yaml') or data_file.endswith('.yml'):
            all_data = self.load_yaml(data_file)
        elif data_file.endswith('.xlsx') or data_file.endswith('.xls'):
            all_data = self.load_excel(data_file)
        else:
            logger.error(f"不支持的数据文件格式: {data_file}")
            raise ValueError(f"不支持的数据文件格式: {data_file}")
        # 查找指定case_id的数据
        for item in all_data:
            if str(item.get('case_id')) == str(case_id):
                logger.info(f"找到测试用例数据: {data_file} -> {case_id}")
                return item

        logger.error(f"未找到测试用例数据: {data_file} -> {case_id}")
        raise ValueError(f"测试用例数据不存在: {case_id}")

    def get_test_data(self, data_file,case_id = None):
        """
        从测试数据中获取指定用例ID的数据
        适用于从用例中找到包含对应id关键字的用例
        """
        # 根据文件扩展名判断数据格式
        if data_file.endswith('.json'):
            all_data = self.load_json(data_file)
        elif data_file.endswith('.yaml') or data_file.endswith('.yml'):
            all_data = self.load_yaml(data_file)
        elif data_file.endswith('.xlsx') or data_file.endswith('.xls'):
            all_data = self.load_excel(data_file)
        else:
            logger.error(f"不支持的数据文件格式: {data_file}")
            raise ValueError(f"不支持的数据文件格式: {data_file}")

        if case_id:
            # 获取指定case_id的数据
            case_data = [item for item in all_data if str(case_id) in str(item.get('case_id'))]
            if case_data:
                logger.info(f"找到测试用例数据")
                return case_data
            logger.error(f"未找到测试用例数据: {data_file} -> {case_id}")
            raise ValueError(f"测试用例数据不存在: {case_id}")
        return all_data

# 单例
test_data = TestDataManager()
# # test_data.get_test_data('login.yaml')
# if __name__ == '__main__':
#     print(test_data.get_test_data('login.yaml','J'))
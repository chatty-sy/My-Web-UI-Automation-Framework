#!/usr/bin/env python3
"""
pytest 自动化测试运行脚本（修复Allure参数触发逻辑）
"""
import argparse  # 导入命令行参数解析模块
from pathlib import Path  # 导入路径操作模块
import subprocess  # 导入子进程模块，用于执行外部命令
import sys  # 导入系统相关的模块
import time  # 导入时间处理模块
import shutil  # 导入高级文件操作模块
from datetime import datetime  # 从datetime模块导入datetime类
from src.common.config import config  # 从配置模块导入config对象

def clean_dir(dir_path):
    """清空目录（若存在）"""
    path = Path(dir_path)
    if path.exists():  # 检查目录是否存在
        shutil.rmtree(path)  # 递归删除整个目录
    path.mkdir(parents=True, exist_ok=True)  # 创建目录（如果已存在不会报错）

def run_pytest(
    test_path,  # 要运行的测试路径
    html_report=False,  # 是否生成HTML报告
    allure_report=False,  # 是否生成Allure静态报告
    allure_serve=False,  # 是否启动Allure服务
    parallel=None,  # 并行进程数
    markers=None  # 测试标记
):
    # 如果没有明确指定Allure参数，检查配置文件设置
    if not allure_report and not allure_serve:  # 如果没有指定Allure报告或服务参数
        try:
            if config.get_report_generate_allure():  # 从配置文件读取是否生成Allure报告的设置
                allure_report = True  # 启用Allure报告
        except Exception as e:  # 捕获异常
            print(f"配置文件中Allure设置读取失败: {e}")  # 打印错误信息

    cmd = [sys.executable, "-m", "pytest", test_path]  # 构建pytest命令：使用当前Python解释器运行pytest模块，执行指定测试路径
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")  # 生成时间戳格式：年月日_时分秒
    allure_results_dir = f"allure-results/{timestamp}"  # 生成Allure结果目录路径
    allure_report_dir = f"allure-report/{timestamp}"  # 生成Allure报告目录路径
    html_report_dir = f"reports/{timestamp}"  # 生成HTML报告目录路径

    # ========== 关键修复1：Allure参数必须与测试命令一起传递 ==========
    if allure_report or allure_serve:  # 如果需要生成Allure报告或启动Allure服务
        clean_dir(allure_results_dir)  # 清空并创建Allure结果目录
        # 核心参数：--alluredir（生成数据）+ --clean-alluredir（清空旧数据）
        cmd.extend(["--alluredir", allure_results_dir, "--clean-alluredir"])  # 向命令添加Allure相关参数

    if html_report:  # 如果需要生成HTML报告
        Path(html_report_dir).mkdir(parents=True, exist_ok=True)  # 创建HTML报告目录
        cmd.extend(["--html", f"{html_report_dir}/report.html", "--self-contained-html"])  # 向命令添加HTML报告相关参数

    if parallel and int(parallel) > 1:  # 如果设置了并行参数且大于1
        cmd.extend(["-n", str(parallel)])  # 向命令添加并行执行参数
    if markers:  # 如果设置了标记参数
        cmd.extend(["-m", markers])  # 向命令添加标记参数
    cmd.extend(["--verbose", "--show-capture=all", "--durations=10", "-p", "no:warnings"])  # 向命令添加通用参数

    print(f"\n🚀 开始执行测试: {' '.join(cmd)}\n")  # 打印即将执行的命令
    start_time = time.time()  # 记录开始执行时间
    exit_code = 1  # 初始化退出码为1（表示失败）

    try:
        # 执行pytest（关键：必须让pytest生成Allure数据）
        result = subprocess.run(cmd, check=False)  # 使用subprocess运行命令，不检查返回码
        exit_code = result.returncode  # 获取命令执行的返回码

        # ========== 关键修复2：检查Allure数据是否生成 ==========
        if allure_report or allure_serve:  # 如果需要生成Allure报告或启动Allure服务
            results_path = Path(allure_results_dir)
            if not any(results_path.iterdir()):  # 检查Allure结果目录是否为空
                print("⚠️ Allure原始数据为空！可能pytest未生成数据，检查allure-pytest是否安装")  # 提示错误信息
            else:  # 如果目录不为空
                if allure_report:  # 如果需要生成Allure静态报告
                    clean_dir(allure_report_dir)  # 清空并创建Allure报告目录
                    subprocess.run(["allure", "generate", allure_results_dir, "-o", allure_report_dir, "--clean"], check=True)  # 生成Allure静态报告
                    print(f"\n📊 Allure静态报告: file://{results_path.resolve()}/index.html")  # 打印Allure报告路径
                if allure_serve:  # 如果需要启动Allure服务
                    print("\n🌐 启动Allure服务（Ctrl+C停止）...")  # 打印启动服务提示
                    subprocess.run(["allure", "serve", allure_results_dir], check=True)  # 启动Allure服务
        if html_report:  # 如果需要生成HTML报告
            html_path = Path(html_report_dir)
            print(f"\n📊 HTML报告: file://{html_path.resolve()}/report.html")  # 打印HTML报告路径
    except Exception as e:  # 捕获执行过程中的异常
        print(f"❌ 执行错误: {str(e)}")  # 打印错误信息
    finally:
        duration = time.time() - start_time  # 计算执行时间
        print(f"\n🕒 用时: {duration:.2f}秒 | 退出码: {exit_code}")  # 打印执行时间和退出码
    return exit_code  # 返回退出码

def main():
    parser = argparse.ArgumentParser(description="pytest 自动化测试运行器")  # 创建命令行参数解析器
    parser.add_argument("test_path", nargs="?", default="src/tests/", help="测试路径（默认: src/tests）")  # 添加位置参数：测试路径
    parser.add_argument("--html", action="store_true", help="生成pytest-html报告")  # 添加--html参数：生成HTML报告
    parser.add_argument("--allure", action="store_true", help="生成Allure静态报告")  # 添加--allure参数：生成Allure静态报告
    parser.add_argument("--allure-serve", action="store_true", help="启动Allure本地服务（优先）")  # 添加--allure-serve参数：启动Allure服务
    parser.add_argument("-n", "--parallel", type=int, help="并行进程数（pytest-xdist）")  # 添加-n/--parallel参数：并行进程数
    parser.add_argument("-m", "--markers", help="运行指定标记用例（如'smoke'）")  # 添加-m/--markers参数：运行指定标记的测试
    args = parser.parse_args()  # 解析命令行参数

    # ========== 关键修复3：确保参数正确传递给run_pytest ==========
    exit_code = run_pytest(
        test_path=args.test_path,  # 传递测试路径参数
        html_report=args.html,  # 传递HTML报告参数
        allure_report=args.allure and not args.allure_serve,  # 传递Allure报告参数（如果同时指定了allure和allure-serve，优先使用allure-serve）
        allure_serve=args.allure_serve,  # 传递Allure服务参数
        parallel=args.parallel,  # 传递并行参数
        markers=args.markers  # 传递标记参数
    )
    sys.exit(exit_code)  # 使用pytest的退出码退出程序

if __name__ == "__main__":  # 当脚本被直接运行时执行
    main()  # 调用main函数
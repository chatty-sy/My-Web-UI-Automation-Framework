import subprocess
import sys
import argparse
from src.common.config import config


def run_pytest(test_path, html_report=False, allure_report=False, allure_serve=False, parallel=None, markers=None,
               verbose=None, capture=None, durations=None, no_warnings=None, tb=None, exitfirst=None, maxfail=None,
               color=None, reportchars=None, skip_markers=None, run_only_markers=None):
    """
    使用subprocess运行pytest，支持多种报告格式和并行执行
    """
    # 构建pytest命令
    cmd = ["pytest"]

    # 添加测试路径
    cmd.append(test_path)

    # 根据参数添加pytest选项
    if html_report:
        cmd.extend(["--html=reports/pytest_report.html", "--self-contained-html"])

    if allure_report or allure_serve:
        cmd.append("--alluredir=allure-results")

    if parallel and parallel > 1:
        cmd.extend([f"-n", str(parallel)])

    # 标记相关的参数 - 只能有一个-m参数
    # 优先级：run_only_markers > skip_markers > markers
    if run_only_markers:
        cmd.extend(["-m", run_only_markers])
    elif skip_markers:
        cmd.extend(["-m", f"not {skip_markers}"])
    elif markers:
        cmd.extend(["-m", markers])

    # 添加pytest配置参数
    if verbose:
        cmd.append("--verbose")  # 等同于 -v

    if capture and capture != 'sys':
        cmd.extend([f"--show-capture={capture}"])

    if durations and durations > 0:
        cmd.extend([f"--durations={durations}"])

    if no_warnings:
        cmd.append("-p no:warnings")

    if tb:
        cmd.extend([f"--tb={tb}"])

    if exitfirst:
        cmd.append("-x")

    if maxfail and maxfail > 0:
        cmd.extend([f"--maxfail={maxfail}"])

    if color:
        cmd.extend([f"--color={color}"])

    if reportchars:
        cmd.extend([f"-r{reportchars}"])

    print(f"执行命令: {' '.join(cmd)}")
    result = subprocess.run(cmd)

    # 如果需要启动Allure服务
    if allure_serve:
        print("启动Allure服务...")
        subprocess.run(["allure", "serve", "allure-results"])

    return result.returncode


def main():
    """
    主函数，处理命令行参数并运行pytest
    """
    parser = argparse.ArgumentParser(description="从配置文件读取参数的pytest自动化测试运行器")
    parser.add_argument("test_path", nargs="?", help="测试路径（命令行优先级最高）")
    parser.add_argument("--html", action="store_true", help="生成pytest-html报告（覆盖配置文件设置）")
    parser.add_argument("--allure", action="store_true", help="生成Allure静态报告（覆盖配置文件设置）")
    parser.add_argument("--allure-serve", action="store_true", help="启动Allure本地服务（覆盖配置文件设置）")
    parser.add_argument("-n", "--parallel", type=int, help="并行进程数（覆盖配置文件设置）")
    parser.add_argument("-m", "--markers", help="运行指定标记用例（如'smoke'）")
    parser.add_argument("--skip-markers", help="跳过指定标记的用例")
    parser.add_argument("--run-only", help="仅运行指定标记的用例")
    
    # 添加更多命令行参数，用于覆盖配置文件设置
    parser.add_argument("--verbose", action="store_true", help="详细输出（覆盖配置文件设置）")
    parser.add_argument("--quiet", action="store_true", help="静默模式，不显示详细输出（覆盖配置文件设置）")
    parser.add_argument("--capture", help="显示捕获的输出（覆盖配置文件设置）")
    parser.add_argument("--durations", type=int, help="显示最慢的测试数量（覆盖配置文件设置）")
    parser.add_argument("--no-warnings", action="store_true", help="不显示警告（覆盖配置文件设置）")
    parser.add_argument("--tb", help="traceback样式（覆盖配置文件设置）")
    parser.add_argument("--exitfirst", action="store_true", help="在第一个错误或失败时停止（覆盖配置文件设置）")
    parser.add_argument("--maxfail", type=int, help="在指定数量的失败后停止（覆盖配置文件设置）")
    parser.add_argument("--color", help="彩色输出（覆盖配置文件设置）")
    parser.add_argument("--reportchars", help="报告字符（覆盖配置文件设置）")
    
    args = parser.parse_args()

    # 从配置文件读取默认值，但允许命令行参数覆盖
    # 如果命令行未指定测试路径，则从配置文件读取
    test_path = args.test_path if args.test_path is not None else config.get_test_path()
    
    html_report = args.html  # 如果命令行指定了--html，则使用命令行值
    allure_report = args.allure and not args.allure_serve  # 如果命令行指定了--allure且未指定--allure-serve，则使用命令行值
    allure_serve = args.allure_serve  # 如果命令行指定了--allure-serve，则使用命令行值
    parallel = args.parallel  # 如果命令行指定了-n，则使用命令行值
    markers = args.markers  # 如果命令行指定了-m，则使用命令行值
    skip_markers = args.skip_markers  # 如果命令行指定了--skip-markers，则使用命令行值
    run_only_markers = args.run_only  # 如果命令行指定了--run-only，则使用命令行值
    
    # 处理pytest配置参数
    verbose = args.verbose  # 如果命令行指定了--verbose，则使用命令行值
    if args.quiet:
        verbose = False  # 如果命令行指定了--quiet，则覆盖verbose设置
    capture = args.capture  # 如果命令行指定了--capture，则使用命令行值
    durations = args.durations  # 如果命令行指定了--durations，则使用命令行值
    no_warnings = args.no_warnings  # 如果命令行指定了--no-warnings，则使用命令行值
    tb = args.tb  # 如果命令行指定了--tb，则使用命令行值
    exitfirst = args.exitfirst  # 如果命令行指定了--exitfirst，则使用命令行值
    maxfail = args.maxfail  # 如果命令行指定了--maxfail，则使用命令行值
    color = args.color  # 如果命令行指定了--color，则使用命令行值
    reportchars = args.reportchars  # 如果命令行指定了--reportchars，则使用命令行值

    # 如果命令行未指定相关参数，则从配置文件读取
    if not args.html and not args.allure and not args.allure_serve:
        # 当没有明确指定报告类型时，根据配置文件决定
        html_report = config.get_report_generate_html()
        allure_report = config.get_report_generate_allure()
        allure_serve = config.get_report_serve_allure()
    
    # 如果命令行未指定并行数，从配置文件读取
    if args.parallel is None:
        parallel = config.get_test_parallel_processes()
    
    # 如果命令行未指定标记，从配置文件读取
    if args.markers is None:
        markers = config.get_test_markers()
        if markers.strip() == '':
            markers = None
    
    # 如果命令行未指定run_only_markers，从配置文件读取
    # 注意：只有当命令行没有指定任何标记相关参数时，才使用配置文件中的run_only_markers
    if args.run_only is None and args.markers is None and args.skip_markers is None:
        run_only_markers = config.get_test_run_only_markers()
        if run_only_markers.strip() == '':
            run_only_markers = None
    elif args.run_only is None:
        run_only_markers = None  # 如果命令行指定了其他标记参数，则不使用配置文件中的run_only_markers

    # 如果命令行未指定skip_markers，从配置文件读取
    if args.skip_markers is None:
        skip_markers = config.get_test_skip_markers()
        if skip_markers.strip() == '':
            skip_markers = None

    # 如果命令行未指定pytest配置参数，从配置文件读取
    if args.verbose is None and not args.quiet:
        verbose = config.get_pytest_verbose()
        
    if args.capture is None:
        capture = config.get_pytest_capture()
        
    if args.durations is None:
        durations = config.get_pytest_durations()
        
    if args.no_warnings is None:
        no_warnings = config.get_pytest_no_warnings()
        
    if args.tb is None:
        tb = config.get_pytest_tb()
        
    if args.exitfirst is None:
        exitfirst = config.get_pytest_exitfirst()
        
    if args.maxfail is None:
        maxfail = config.get_pytest_maxfail()
        
    if args.color is None:
        color = config.get_pytest_color()
        
    if args.reportchars is None:
        reportchars = config.get_pytest_reportchars()

    exit_code = run_pytest(
        test_path=test_path,
        html_report=html_report,
        allure_report=allure_report,
        allure_serve=allure_serve,
        parallel=parallel,
        markers=markers,
        verbose=verbose,
        capture=capture,
        durations=durations,
        no_warnings=no_warnings,
        tb=tb,
        exitfirst=exitfirst,
        maxfail=maxfail,
        color=color,
        reportchars=reportchars,
        skip_markers=skip_markers,
        run_only_markers=run_only_markers
    )
    sys.exit(exit_code)


if __name__ == "__main__":  # 当脚本被直接运行时执行
    main()  # 调用main函数
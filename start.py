#!/usr/bin/env python3
"""
AI 简历优化 Agent - 一键启动脚本
自动检查环境并启动前后端服务
"""
import subprocess
import sys
import os
import time
import requests
import platform


def check_ollama_running():
    """检查 Ollama 是否正在运行"""
    try:
        response = requests.get('http://localhost:11434/api/tags', timeout=2)
        if response.status_code == 200:
            return True
    except:
        pass
    return False


def check_model_available():
    """检查 qwen2.5 模型是否已下载"""
    try:
        response = requests.get('http://localhost:11434/api/tags', timeout=2)
        if response.status_code == 200:
            models = response.json().get('models', [])
            model_names = [model.get('name', '') for model in models]
            return any('qwen2.5' in name for name in model_names)
    except:
        pass
    return False


def find_node_executable():
    """
    兼容 Windows 查找 Node.js 可执行文件
    返回 node.exe 完整路径，找不到返回 None
    """
    if platform.system() != 'Windows':
        # 非 Windows 系统直接返回 node
        return 'node'

    # Windows 系统优先用 where 命令查找
    try:
        result = subprocess.run(
            ['where', 'node'],
            capture_output=True,
            text=True,
            encoding='utf-8',
            timeout=10
        )
        # 提取第一个有效路径
        node_paths = [p.strip() for p in result.stdout.split('\n') if p.strip() and os.path.exists(p.strip())]
        if node_paths:
            return node_paths[0]
    except:
        pass

    # 手动检查常见安装路径
    common_paths = [
        r"C:\Program Files\nodejs\node.exe",
        r"C:\Program Files (x86)\nodejs\node.exe",
        os.path.expanduser(r"~\AppData\Roaming\npm\node.exe"),
        r"D:\nodejs\node.exe"
    ]

    for path in common_paths:
        if os.path.exists(path):
            return path

    return None


def start_backend():
    """启动后端服务"""
    print("🚀 启动后端服务...")
    backend_dir = os.path.join(os.path.dirname(__file__), 'backend')

    # 检查依赖文件
    requirements_file = os.path.join(backend_dir, 'requirements.txt')
    if not os.path.exists(requirements_file):
        print("❌ requirements.txt 不存在")
        return False

    # 安装依赖（显示进度，不隐藏输出）
    print("📦 检查/安装 Python 依赖...")
    try:
        subprocess.run(
            [sys.executable, '-m', 'pip', 'install', '-r', requirements_file],
            check=True,
            text=True,
            encoding='utf-8'
        )
    except subprocess.CalledProcessError as e:
        print(f"❌ 依赖安装失败: {e}")
        return False

    # 启动后端（保留输出便于调试）
    try:
        # 确保目录存在
        os.makedirs(backend_dir, exist_ok=True)
        os.chdir(backend_dir)

        # 启动后端并保留控制台输出
        backend_process = subprocess.Popen(
            [sys.executable, 'main.py'],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding='utf-8'
        )

        # 短暂等待确保后端启动
        time.sleep(2)

        print("✅ 后端服务启动中 (http://localhost:8000)")
        return True
    except Exception as e:
        print(f"❌ 后端启动失败: {str(e)}")
        return False


# def start_frontend():
#     """启动前端服务（优化 Windows 兼容性）"""
#     print("\n🎨 启动前端服务...")
#     frontend_dir = os.path.join(os.path.dirname(__file__), 'frontend')
#
#     # 检查前端目录
#     if not os.path.exists(frontend_dir):
#         print(f"❌ frontend 目录不存在: {frontend_dir}")
#         return False
#
#     # 查找 Node.js 可执行文件
#     node_path = find_node_executable()
#     if not node_path:
#         print("❌ 未检测到 Node.js，请先安装 Node.js (https://nodejs.org/zh-cn/download/)")
#         print("   安装后建议重启终端/IDE，确保环境变量生效")
#         return False
#
#     # 检查 Node 版本
#     try:
#         result = subprocess.run(
#             [node_path, '--version'],
#             check=True,
#             capture_output=True,
#             text=True,
#             encoding='utf-8'
#         )
#         node_version = result.stdout.strip()
#         print(f"✅ 检测到 Node.js: {node_version}")
#
#         # 检查 Node 版本是否满足要求 (>=18)
#         version_num = node_version.lstrip('v').split('.')[0]
#         if int(version_num) < 18:
#             print(f"⚠️ 警告: Node.js 版本 {node_version} 过低，建议升级到20.x LTS")
#     except Exception as e:
#         print(f"❌ 检查 Node.js 版本失败: {e}")
#         return False
#
#     # 切换到前端目录
#     os.chdir(frontend_dir)
#
#     # 检查 package.json
#     package_json_path = os.path.join(frontend_dir, 'package.json')
#     if not os.path.exists(package_json_path):
#         print(f"❌ package.json 不存在: {package_json_path}")
#         return False
#
#     # 找到 npm 路径（和 node 同目录）
#     npm_path = os.path.join(os.path.dirname(node_path), 'npm.cmd' if platform.system() == 'Windows' else 'npm')
#     if not os.path.exists(npm_path):
#         npm_path = 'npm'  # 兜底
#
#     # 安装依赖（如果需要）
#     node_modules_path = os.path.join(frontend_dir, 'node_modules')
#     if not os.path.exists(node_modules_path):
#         print("📦 安装前端依赖（首次运行可能需要几分钟）...")
#         try:
#             # 执行 npm install，显示详细输出
#             subprocess.run(
#                 [npm_path, 'install'],
#                 check=True,
#                 text=True,
#                 encoding='utf-8',
#                 timeout=300  # 5分钟超时
#             )
#             print("✅ 前端依赖安装完成")
#         except subprocess.TimeoutExpired:
#             print("❌ npm install 执行超时（超过5分钟）")
#             return False
#         except subprocess.CalledProcessError as e:
#             print(f"❌ 前端依赖安装失败: {e}")
#             return False
#
#     # 启动前端服务
#     try:
#         # 启动前端并保留输出
#         frontend_process = subprocess.Popen(
#             [npm_path, 'run', 'dev'],
#             stdout=subprocess.PIPE,
#             stderr=subprocess.STDOUT,
#             text=True,
#             encoding='utf-8'
#         )
#
#         # 短暂等待确保前端启动
#         time.sleep(3)
#
#         print("✅ 前端服务启动中 (http://localhost:5173)")
#         return True
#     except Exception as e:
#         print(f"❌ 前端启动失败: {str(e)}")
#         return False


def wait_for_service(url, max_attempts=30, interval=2):
    """等待服务启动"""
    print(f"⏳ 等待服务启动 {url}...")
    for i in range(max_attempts):
        try:
            response = requests.get(url, timeout=2)
            if response.status_code == 200:
                print("✅ 服务已就绪！")
                return True
        except requests.exceptions.ConnectionError:
            pass
        except Exception as e:
            print(f"   检查服务时出错: {str(e)}")

        time.sleep(interval)
        if (i + 1) % 5 == 0:
            print(f"   尝试 {i + 1}/{max_attempts}...")

    print("❌ 服务启动超时")
    return False


def main():
    print("=" * 60)
    print("🤖 AI 简历优化 Agent - 一键启动")
    print("=" * 60)

    # 检查 Ollama
    print("\n🔍 检查 Ollama 服务...")
    if not check_ollama_running():
        print("❌ Ollama 未运行，请先启动 Ollama:")
        print("   - macOS/Linux: 在终端运行 'ollama serve'")
        print("   - Windows: 打开 Ollama 应用程序（桌面/开始菜单）")
        print("\n📥 确保 qwen2.5 模型已下载:")
        print("   在终端执行: ollama pull qwen2.5")
        return False

    print("✅ Ollama 服务已运行")

    # 检查模型
    print("🔍 检查 qwen2.5 模型...")
    if not check_model_available():
        print("❌ qwen2.5 模型未找到")
        print("📥 请在终端执行以下命令下载模型:")
        print("   ollama pull qwen2.5")
        return False

    print("✅ qwen2.5 模型已就绪")

    # 保存原始工作目录
    original_dir = os.getcwd()

    try:
        # 启动后端
        if not start_backend():
            return False

        # 等待后端启动（调整检查地址，通常 FastAPI 根路径是 /docs 或 /health）
        if not wait_for_service('http://localhost:8000/docs'):
            print("⚠️ 后端服务可能未完全启动，但继续尝试启动前端...")

        # 启动前端
        # if not start_frontend():
        #     return False

        # 等待前端启动
        # if not wait_for_service('http://localhost:5173'):
        #     print("⚠️ 前端服务可能未完全启动，但服务已尝试启动...")

        print("\n" + "=" * 60)
        print("🎉 所有服务启动成功！")
        print("=" * 60)
        print("\n📱 访问地址:")
        # print("   前端界面: http://localhost:5173")
        print("   后端 API: http://localhost:8000")
        print("   API 文档: http://localhost:8000/docs")
        print("\n💡 提示: 按 Ctrl+C 停止所有服务")
        print("=" * 60)

        # 保持脚本运行
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n\n👋 正在停止服务...")
            # 这里可以添加停止服务的逻辑
            sys.exit(0)

    finally:
        # 恢复原始目录
        os.chdir(original_dir)


if __name__ == '__main__':
    # 设置 Windows 控制台编码
    if platform.system() == 'Windows':
        try:
            os.system('chcp 65001 >nul')  # 设置 UTF-8 编码
        except:
            pass

    # 运行主函数
    if not main():
        print("\n❌ 启动失败，请检查以上错误信息并解决后重试")
        sys.exit(1)
# 简单的Python测试
print("Python测试成功")
import sys
print(f"Python版本: {sys.version}")

# 尝试导入django
try:
    import django
    print(f"Django版本: {django.__version__}")
except ImportError as e:
    print(f"导入Django失败: {e}")
    import traceback
    traceback.print_exc()
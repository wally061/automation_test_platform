from datetime import datetime
from .models import WebTestResult


def execute_single_test_case(test_case, browser):
    """执行单个测试用例"""
    import time
    
    try:
        # 模拟测试执行
        start_time = datetime.now()
        time.sleep(0.5)  # 模拟执行时间
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        
        # 检查测试步骤是否存在
        if not test_case.steps.exists():
            status = 'error'
            error_message = '测试用例没有定义测试步骤'
        else:
            # 简单模拟测试结果，50%概率通过
            status = 'pass' if time.time() % 2 == 0 else 'fail'
            error_message = None if status == 'pass' else '模拟测试失败'
        
        # 保存测试结果
        WebTestResult.objects.create(
            test_case=test_case,
            browser=browser,
            status=status,
            start_time=start_time,
            end_time=end_time,
            duration=duration,
            error_message=error_message
        )
        
        return {
            'test_case_id': test_case.id,
            'test_case_name': test_case.name,
            'status': status,
            'start_time': start_time.isoformat(),
            'end_time': end_time.isoformat(),
            'duration': duration,
            'error_message': error_message
        }
    except Exception as e:
        return {
            'test_case_id': test_case.id,
            'test_case_name': test_case.name,
            'status': 'error',
            'error_message': str(e)
        }

from django.http import JsonResponse

# 测试JsonResponse功能
def test_json():
    response = JsonResponse({'message': '测试成功'})
    print(response.content)
    return response

if __name__ == '__main__':
    test_json()
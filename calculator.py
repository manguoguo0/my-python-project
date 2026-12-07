def add(a, b):
    # 返回两个参数的和
    return a + b

def subtract(a, b):
    # 返回两个参数的差
    return a - b

def multiply(a, b):
    # 返回两个参数的积
    return a * b

def divide(a, b):
    # 返回两个参数的商，除0判断
    if b == 0:
        raise ValueError("不能除以0")
    return a / b

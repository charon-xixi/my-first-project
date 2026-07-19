# 这是我的第一个 Python 程序

def greet(name):
    """打招呼的函数"""
    return f"你好，{name}！欢迎来到编程世界 🎉"

def add(a, b):
    """加法函数"""
    return a + b

# 程序入口
if __name__ == "__main__":
    # 调用函数
    print(greet("charon"))

    # 做个简单计算
    result = add(3, 7)
    print(f"3 + 7 = {result}")

    # 问用户一个问题
    answer = input("你想学编程做什么？（网站/数据分析/自动化/还没想好）：")

    if answer == "":
        print("没关系，慢慢来，先体验一下编程的感觉！")
    elif "网站" in answer:
        print("不错！前端 HTML/CSS/JS + 后端 Python 都是很好的选择")
    elif "数据" in answer:
        print("Python 是数据分析的首选语言，选对了！")
    elif "自动" in answer:
        print("Python 做自动化非常方便，你会有很多乐趣")
    else:
        print(f"「{answer}」也是个好方向，Python 都能做！")

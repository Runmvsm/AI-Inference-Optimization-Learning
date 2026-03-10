# def sleep():
#     import random
#     import time
#     print("睡梦中......")
#     time.sleep(random.randint(1,3))
# print("我要睡觉了")
# sleep()
# print("我起床了")

#闭包写法（装饰器一般写法）
# def outer(func):
#     def inner():
#         print("我要睡觉了")
#         func()
#         print("我起床了")
#     return inner
#
# def sleep():
#     import random
#     import time
#     print("睡梦中......")
#     time.sleep(random.randint(1,5))
# fn=outer(sleep)
# fn()


#语法糖写法
# def outer(func):
#     def inner():
#         print("我要睡觉了")
#         func()
#         print("我起床了")
#     return inner
#
# @outer
# def sleep():
#     import random
#     import time
#     print("睡梦中......")
#     time.sleep(random.randint(1,5))
# sleep()

# 练习1：写一个计时装饰器，统计函数运行时间_name_

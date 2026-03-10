# def outer(log):
#
#     def inner(msg):
#         print(f"<{log}>{msg}<{log}>")
#
#     return inner
#
# fn1=outer("黑马程序员")
# fn1("大家好")
# fn1("dajiahao")

# nonlocal的使用
# def outer(num1):
#
#     def inner(num2):
#         nonlocal num1
#         num1+=num2
#         print(num1)
#
#     return inner
# fn=outer(10)
# fn(10)
# # fn(10)

# atm
def account_create(initial_amount=0):

    def atm(num, deposit=True):
        if deposit:
            nonlocal initial_amount
            initial_amount+=num
            print(f"存款：+{num}，账户余额：{initial_amount}")
        else:
            initial_amount-=num
            print(f"取款：-{num}，账户余额：{initial_amount}")

    return atm
atm=account_create()
atm(100)
atm(200)
atm(100,False)
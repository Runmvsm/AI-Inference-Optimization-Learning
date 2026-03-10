# import numpy as np
# a=np.array([6,7,8],dtype=np.int64)
# print(a)
# print(a.dtype)
#
# b=np.array([1.2,1.3,5.1])
# print(b)
# print(b.dtype)
# print(b.itemsize)
# 一维数组的创建

# import numpy as np
# b=np.array([(1.5,2,3),(4,5,6)])
# print(b)
#
# c=np.array([[1,2],[3,4]],dtype=complex)
# print(c)
#
# print(np.zeros((3,4)))
#
# print(np.ones((2,3,4),dtype=np.int16))
#
# a=np.empty((2,3))
# a[0,0]=10
# print(a)

# import numpy as np
# print(np.arange(10,30,5))
# print(np.arange(0,2,0.3))

# from numpy import pi
# import numpy as np
# a=np.linspace(0,2,9)
# print(a)
# x=np.linspace(0,2*pi,100)
# print(x)
# f=np.sin(x)
# print(f)

# # 打印阵列
# import numpy as np
# a=np.arange(6)
# print(a)
# b=np.arange(12).reshape(4,3)
# print(a,b)
# c=np.arange(24).reshape(2,3,4)
# print(c)

# print(np.arange(10000))
# #强制打印整个数组
# import sys
# np.set_printoptions(threshold=sys.maxsize)
# print(np.arange(10000))
# np.set_printoptions(threshold=np.inf)
# print(np.arange(10000))

# import numpy as np
# a=np.arange(10)**3
# print(a[2])
# print(a[2:5])
# a[:6:2]=1000
# print(a)
# print(a[::-1])
# for i in a:
#     print(i**(1/3))
#
# def f(x,y):
#     return 10*x+y
# b=np.fromfunction(f,(5,4),dtype=int)
# print(b)
# print(b[2,3])
# print(b[0:5,1])
# print(b[:,1])
# print(b[1:3,:])
# print(b[-1])

# #练习
# import time
# def timer(func):
#     def wrapper(*args,**kwargs):
#         start=time.time()
#         result=func(*args,**kwargs)
#         print(f"{func._name_}运行时间：{time.time()-start:.4f}秒")
#         return result
#     return wrapper
# @timer
# def matrix_multiply(a,b):
#     return[[sum(x*y for x,y in zip(row,col))for col in zip(*b)]for row in a]
# if __name__=="_main_":
#     import random
#     a=[[random.random()for_in range(100)]for_in range(100)]
#     b=[[random.random()for_in range(100)]for_in range(100)]
#     result=matrix_multiply(a,b)

#练习
# import numpy as np
# arr1=np.array([[1,2,3],[4,5,6]],dtype=np.float32)
# arr2=np.zeros((100,100))
# arr3=np.random.randn(3,224,224)
# print(arr1[0,:])
# print(arr3[:,:112,:112].shape)
# print(arr1.reshape(6,1))
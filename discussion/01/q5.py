bottles = 99
take = 1
	
def pass_it(around):
	bottles = 98
	return take

remaining = bottles - pass_it(bottles)
bottles = remaining
""" 
   1) 什么决定了环境图中出现的不同框架的数量？ D

A 代码中定义的函数的数量
B代码中函数调用表达式的数量
C代码中返回语句的数量
D运行代码时调用用户定义函数的次数
2) pass(bottles) 的返回值会发生什么？ B

A它被用作全局框架中 remaining 的新值
B它被用作全局框架中 bottles 的新值
C它被用作全局框架中 pass 的新值
D以上都不是
3) 行 bottles = 98 对全局框架有什么影响？ A

A它会暂时改变全局框架中 bottles 变量所绑定的值。
B它永久更改绑定到全局框架中 bottles 的值。
C它对全局框架没有影响。
"""
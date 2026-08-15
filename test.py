#
# def functionname(formal_args, *var_args_tuple ):
#    "函数_文档字符串"
import os

from langchain_openai import ChatOpenAI
from openai import base_url


#    formal_args="string"
#    print(formal_args+"plus:"+ str(var_args_tuple))
#
# functionname("a","b","c","d","e",3)


# class Father(object):
#    def __init__(self, name):
#       self.name = name
#       print("name: %s" % (self.name))
#
#    def getName(self):
#       return 'Father ' + self.name
#
#
# class Son(Father):
#    def __init__(self, name):
#       super(Son, self).__init__(name)
#       print("hi")
#       self.name = name
#
#    def getName(self):
#       return 'Son ' + self.name
#
#
# if __name__ == '__main__':
#    son = Son('runoob')
#    super(Son,son)
#    print(son.getName())
# class A:
#    def hello(self):
#       print("A")
#
#
# class B(A):
#    def hello(self):
#       super().hello()
#       print("B")
#
#
# class C(A):
#    def hello(self):
#       super().hello()
#       print("C")
#
#
# class D(B, C):
#    pass
#
#
# d = D()
# print(d.__repr__)
#
# a = [ 1,2,3,4,5 ]
# print(a[0:])
# print(os.environ)


# print(os.getenv("TEST"))



from langchain.agents import create_agent
from langchain_deepseek import ChatDeepSeek
import json
def get_weather(city: str) -> str:
# print(os.getenv("OPENROUTER_API_KEY"))
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"

# import agent_demo//不用导入当前包，也能初始化环境变量
print(os.getenv("DEEPSEEK_API_KEY"))
# model=ChatDeepSeek(
#     model="deepseek-v4-flash",
#     api_key=os.environ.get("DEEPSEEK_API_KEY"),
#     base_url="https://api.deepseek.ai/",
# )

# llm = ChatOpenAI(
#     model="glm-4",
#     api_key=os.getenv("zhipuai_api_key"),
#     base_url=os.getenv("zhipuai_base_url"),
# )
#
# agent = create_agent(
#     model=llm,
#     tools=[get_weather],
#     system_prompt="You are a helpful assistant",
# )
#
# prompt="""
# 你是一个聊天助手。
# """
# messages=[
#     ("system", prompt),
#     ("user","""
#         你是什么模型。
#         """ ),
# ]
# # re=model.invoke(messages)
# re=llm.invoke(messages)
# print(re.content)

#test

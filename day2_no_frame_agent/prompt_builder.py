"""
    这是一个创建无agent框架的agnet的历史消息创建文件
"""



# history,user_input=[]#解包赋值，错误写法
class User_Messages():
    """
    user_input :构造用
    history :用户历史信息->历史所有消息
    messages:要发送给agent的最终消息
    """
    history=[]
    messages=[]
    prompt1 = """
            你是一个会议助手。
            输入：会议记录
            输出：
            1. 会议摘要（200 字以内）
            2. 待办事项列表，每项包含：
               - 任务
               - 负责人
               - 截止时间（如无则写“未明确”）

            输出严格使用 JSON 格式。
            """
    prompt2 = "你是一个聊天助手"
    def __init__(self, user_input:str):
        # self.user_input,self.history = [], []  # 正确写法
        # self.user_input, self.history = []  # 错误写法，这样会解包集合
        # self.user_input = user_input

        self.messages=[
            {"role":"system","content": self.prompt2},
            {"role":"user","content": user_input},
        ]
        for m in self.messages:
            self.history.append(m)


    def conversation(self,user_input:str,re:str)->list:
        self.history.append({"role":"assistant","content": re})
        self.history.append({"role":"user","content": user_input},)
        return self.history


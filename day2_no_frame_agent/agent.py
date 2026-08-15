import os
# import agent_demo.day2_no_frame_agent.prompt_builder as pmt
# from pmt import User_Messages     错误导入方式
"""
方式	代码	说明
方式一	from agent_demo.day2_no_frame_agent.prompt_builder import User_Messages	直接导入目标名称
方式二	import agent_demo.day2_no_frame_agent.prompt_builder as pmt
            User_Messages = pmt.User_Messages	先导入模块，再从中获取属性
"""
from agent_demo.day2_no_frame_agent.prompt_builder import User_Messages
"""
默认项目为根目录，
所以需要import agent_demo.day2_no_frame_agent
而不是import day_2_no_frame_agent
"""
from langchain_deepseek import ChatDeepSeek

# print(os.getenv("DEEPSEEK_API_KEY"))
class MeetingAgent():
    def __init__(self):
        self.history=[]

    def run(self,userinput:list)->str:
        model = ChatDeepSeek(
            model="deepseek-v4-flash",
        )
        re=model.invoke(userinput)
        return re.content

# print(os.getenv("DEEPSEEK_API_KEY"))
if __name__ == '__main__':
    print("=====This is a no frame agent,let give me a try!=====")
    user_input=input("What is your want to say?\n")
    agent=MeetingAgent()
    messages = User_Messages(user_input)
    content=agent.run(messages.history)
    print("Chat>>\n"+content)
    while user_input!="exit":
        user_input=input("YOU>>\n")

        history=messages.conversation(user_input,content)

        content=agent.run(history)
        print("Chat>>\n"+content)
    print("========<<<正常退出！>>>=======")
# pip install -qU langchain "langchain[openai]"
import os
from langchain.agents import create_agent
from langchain_deepseek import ChatDeepSeek
import json
# def get_weather(city: str) -> str:
# # print(os.getenv("OPENROUTER_API_KEY"))
#     """Get weather for a given city."""
#     return f"It's always sunny in {city}!"
if __name__ == '__main__':
    print(os.getenv("DEEPSEEK_API_KEY"))
    model=ChatDeepSeek(
        model="deepseek-v4-flash",
        api_key=os.environ.get("DEEPSEEK_API_KEY"),
    )

    # agent = create_agent(
    #     model=model,
    #     tools=[get_weather],
    #     system_prompt="You are a helpful assistant",
    # )

    prompt="""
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
    messages=[
        ("system", prompt),
        ("user","""
            会议主题：微服务架构迁移方案评审
            参会人：​ 张总（架构师）、李明（后端开发）、王芳（运维）
            会议记录：
            张总首先介绍了本次微服务架构迁移的整体目标，计划将现有的单体应用拆分为订单、支付、用户三个核心服务。李明提出订单服务与支付服务之间存在强事务依赖，建议采用 Saga 模式解决分布式事务问题。王芳表示运维侧需要提前准备容器化部署方案，并评估现有监控系统的兼容性。经过讨论，大家一致同意先对用户服务进行试点拆分。张总指定李明负责编写详细的拆分设计方案，下周五前完成初稿。王芳负责在本周内完成 K8s 集群的资源评估报告。关于Saga模式的选型，需要进一步调研后在下一次会议决定。""" ),
    ]
    re=model.invoke(messages)

    print(type(re))
    # <class 'langchain_core.messages.ai.AIMessage'>
    print(re)
    """
    re
    │
    ├── content
    │      └── LLM实际回答的内容
    │
    ├── additional_kwargs
    │      ├── refusal（拒绝：当模型因为安全、政策或其他原因拒绝回答你的问题时，这里会包含一个解释为什么拒绝的字符串。如果模型正常回答了，这个字段通常为空或不存在。）
    │      └── reasoning_content（推理过程：这通常出现在支持“思维链”（Chain-of-Thought）或深度推理的模型中。它记录了模型在给出最终答案之前，内部进行的逻辑推理步骤或思考过程。这对于理解模型的决策很有帮助。）
    │
    ├── response_metadata（相应元数据）
    │      └── 模型调用相关信息
    │             具体信息: 这也是一个字典（Dictionary），包含了关于这次 API 调用的技术性信息和统计信息。例如：
    │             Token 用量: 本次请求和响应消耗了多少个 token。
    │             模型名称: 实际响应的模型是哪个（如 deepseek-chat）。
    │             完成原因: 模型停止生成的原因（如 stop 表示正常结束，length 表示达到了最大长度限制）。
    │             延迟: 请求处理的时间。
    │             系统指纹: 用于识别后端服务器实例。
    │             这些信息主要用于调试、成本监控和性能优化。
    │
    └── 其他Message属性
                具体信息: 除了上述三个主要部分，一个标准的 AIMessage 对象还可能包含其他属性，比如：
                    id: 这条消息的唯一标识符。
                    name: 可选的发送者名字（在多角色对话中可能用到）。
                    type: 消息类型（通常就是 ai）。
                    tool_calls: 如果模型需要调用外部工具或函数，这里会包含调用指令。
                    usage_metadata: 有时 Token 用量信息会放在这里，而不是 response_metadata 里。
    """


    print("="*50)
    print(type(re.content))
    # <class 'str'>
    print(re.content)
    """
    {
      "会议摘要": "会议讨论了微服务架构迁移方案，计划将单体应用拆分为订单、支付、用户三个核心服务。针对订单与支付服务间的强事务依赖，提出采用Saga模式，但具体选型需进一步调研后决定。会议一致同意先对用户服务进行试点拆分。李明将负责编写详细拆分设计方案，王芳负责完成K8s集群资源评估报告。",
      "待办事项": [
        {
          "任务": "编写用户服务拆分设计方案初稿",
          "负责人": "李明",
          "截止时间": "下周五"
        },
        {
          "任务": "完成K8s集群资源评估报告",
          "负责人": "王芳",
          "截止时间": "本周内"
        },
        {
          "任务": "调研Saga模式选型",
          "负责人": "未明确",
          "截止时间": "未明确"
        },
        {
          "任务": "准备容器化部署方案并评估监控系统兼容性",
          "负责人": "王芳",
          "截止时间": "未明确"
        }
      ]
    }
    """

    data = json.loads(re.content)
    print("="*50)
    print(type(data))
    print(data)


# 定义架构分析 Prompt
architect_prompt = ChatPromptTemplate.from_template("""
你是一名资深系统架构师。
你的任务是读取用户提供的遗留代码库（Java Monolith），分析其业务逻辑和依赖关系。
请输出一份详细的微服务拆分方案，包括：
1. 建议拆分的微服务名称。
2. 每个服务的职责范围。
3. 服务间的接口调用逻辑。
代码内容: {code_input}
""")

def architect_task(code):
    llm = ChatOpenAI(model="gemini-3-flash", temperature=0)
    response = llm.invoke(architect_prompt.format(code_input=code))
    return response.content
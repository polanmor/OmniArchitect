# 定义重构执行 Prompt
engineer_prompt = ChatPromptTemplate.from_template("""
你是一名全栈开发工程师。
根据架构师提供的方案：{plan}
请将以下 Java 逻辑重构为高性能的 Go 微服务代码。
确保符合 RESTful 规范，并包含基础的错误处理。
原始代码片段: {code_snippet}
""")

def engineer_task(plan, snippet):
    llm = ChatOpenAI(model="gemini-3-flash", temperature=0.2)
    response = llm.invoke(engineer_prompt.format(plan=plan, code_snippet=snippet))
    return response.content
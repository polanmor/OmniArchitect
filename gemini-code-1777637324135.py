def validation_loop(new_code, original_logic):
    """
    闭环逻辑流：
    1. 生成测试用例
    2. 运行并对比结果
    3. 如果失败，将错误日志反馈给工程师 Agent 重新修复
    """
    max_retries = 3
    attempt = 0
    
    while attempt < max_retries:
        # 1. QA Agent 生成并执行测试
        test_result = run_simulated_tests(new_code, original_logic)
        
        if test_result["status"] == "PASSED":
            return "重构成功并通过验证"
        
        # 2. 如果失败，将反馈发送回 Engineer Agent
        print(f"验证失败，正在进行第 {attempt+1} 次自主修复...")
        new_code = engineer_fix_task(new_code, test_result["error_log"])
        attempt += 1
        
    return "达到最大重试次数，需人工介入"
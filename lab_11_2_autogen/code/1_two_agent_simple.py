"""
Lab 11.2.1: AutoGen - Two-Agent Simple Chat
Chỉ hội thoại, không dùng tool
"""

from autogen import AssistantAgent, UserProxyAgent


def main():
    print("="*60)
    print("AutoGen - Two Agent Simple Chat")
    print("="*60)
    
    # LLM config - sử dụng OpenAI hoặc Qwen
    config_list = [
        {
            "model": "gpt-4o-mini",  # Hoặc "gpt-3.5-turbo"
            "api_key": "sk-",  # Nhập API key tại đây
        }
    ]
    
    llm_config = {"config_list": config_list, "temperature": 0.5}
    
    # Tạo Assistant Agent
    assistant = AssistantAgent(
        name="Assistant",
        llm_config=llm_config,
        system_message=(
            "You are a helpful AI assistant. "
            "Solve tasks step by step. "
            "Reply with TERMINATE when task is complete."
        )
    )
    
    # Tạo User Proxy Agent (thực thi code)
    user_proxy = UserProxyAgent(
        name="User",
        human_input_mode="NEVER",
        code_execution_config={
            "work_dir": ".",
            "use_docker": False
        },
        max_consecutive_auto_reply=5,
        is_termination_msg=lambda msg: "TERMINATE" in (msg.get("content") or "")
    )
    
    # Bắt đầu hội thoại
    print("\n[*] Bắt đầu hội thoại...\n")
    
    user_proxy.initiate_chat(
        assistant,
        message="Viết một hàm Python để tính Fibonacci(10). Sau đó chạy nó."
    )
    
    print("\n" + "="*60)
    print("✓ Hội thoại kết thúc")
    print("="*60)


if __name__ == "__main__":
    main()

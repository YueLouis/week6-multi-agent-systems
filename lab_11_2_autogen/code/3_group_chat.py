"""
Lab 11.2.3: AutoGen - Group Chat
Manager + Planner + Coder + Critic + Reporter
"""

from autogen import AssistantAgent, UserProxyAgent, GroupChat, GroupChatManager, register_function
from network_helpers import toolkit


def main():
    print("="*60)
    print("AutoGen - Group Chat (5 Agents)")
    print("="*60)
    
    config_list = [
        {
            "model": "gpt-4o-mini",
            "api_key": "sk-",  # Nhập API key
        }
    ]
    
    llm_config = {"config_list": config_list, "temperature": 0.5}
    
    # Wrapper functions
    def ping_host(host: str, count: int = 4) -> dict:
        return toolkit.ping_host(host, count)
    
    def dns_lookup(hostname: str) -> dict:
        return toolkit.dns_lookup(hostname)
    
    def port_check(host: str, port: int) -> dict:
        return toolkit.port_check(host, port)
    
    # Tạo các agents
    
    # 1. Planner - Phân tích task
    planner = AssistantAgent(
        name="Planner",
        llm_config=llm_config,
        system_message="You are a planning expert. Break down the diagnostics task into steps."
    )
    
    # 2. Coder - Thực thi tool
    coder = AssistantAgent(
        name="Coder",
        llm_config=llm_config,
        system_message=(
            "You are a network diagnostics tool. "
            "Execute the planned steps using available tools. Be detailed."
        )
    )
    
    # 3. Critic - Bình luận
    critic = AssistantAgent(
        name="Critic",
        llm_config=llm_config,
        system_message=(
            "You are a quality reviewer. "
            "Check the diagnostics results for accuracy and completeness."
        )
    )
    
    # 4. Reporter - Viết báo cáo
    reporter = AssistantAgent(
        name="Reporter",
        llm_config=llm_config,
        system_message=(
            "You are a professional report writer. "
            "Generate a clear summary of diagnostic findings."
        )
    )
    
    # 5. User Proxy - Thực thi code
    user_proxy = UserProxyAgent(
        name="User",
        human_input_mode="NEVER",
        code_execution_config=False,
        max_consecutive_auto_reply=5,
        is_termination_msg=lambda msg: "TERMINATE" in (msg.get("content") or "")
    )
    
    # Đăng ký tools cho Coder
    print("\n[*] Đăng ký tools...\n")
    
    register_function(
        ping_host,
        caller=coder,
        executor=user_proxy,
        name="ping_host",
        description="Ping a host"
    )
    
    register_function(
        dns_lookup,
        caller=coder,
        executor=user_proxy,
        name="dns_lookup",
        description="Lookup DNS"
    )
    
    register_function(
        port_check,
        caller=coder,
        executor=user_proxy,
        name="port_check",
        description="Check port"
    )
    
    # Tạo Group Chat
    print("[*] Tạo group chat với 5 agents...\n")
    
    group_chat = GroupChat(
        agents=[user_proxy, planner, coder, critic, reporter],
        messages=[],
        max_round=12,
        speaker_selection_method="round_robin"  # Thay thành "auto" để thông minh hơn
    )
    
    manager = GroupChatManager(groupchat=group_chat, llm_config=llm_config)
    
    # Bắt đầu hội thoại
    print("[*] Bắt đầu group chat...\n")
    print("="*60 + "\n")
    
    user_proxy.initiate_chat(
        manager,
        message=(
            "Em tên Tín, hãy thực hiện network diagnostic cho example.com:\n"
            "1. Check DNS resolution\n"
            "2. Ping the host\n"
            "3. Check ports 80 and 443\n"
            "4. Summarize findings in a professional report"
        )
    )
    
    print("\n" + "="*60)
    print("✓ Group chat kết thúc")
    print("="*60)


if __name__ == "__main__":
    main()

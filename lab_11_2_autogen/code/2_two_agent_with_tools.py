"""
Lab 11.2.2: AutoGen - Two-Agent với Network Tools
Agent có thể gọi hàm ping, DNS lookup
"""

from autogen import AssistantAgent, UserProxyAgent, register_function
from network_helpers import toolkit


def main():
    print("="*60)
    print("AutoGen - Two Agent với Network Tools")
    print("="*60)
    
    # LLM config
    config_list = [
        {
            "model": "gpt-4o-mini",
            "api_key": "sk-",  # Nhập API key
        }
    ]
    
    llm_config = {"config_list": config_list, "temperature": 0.3}
    
    # Wrapper functions (các tools)
    def ping_host(host: str, count: int = 4) -> dict:
        """Ping một host để kiểm tra kết nối"""
        return toolkit.ping_host(host, count)
    
    def dns_lookup(hostname: str) -> dict:
        """Lookup DNS để lấy IP"""
        return toolkit.dns_lookup(hostname)
    
    def port_check(host: str, port: int, timeout: int = 5) -> dict:
        """Kiểm tra port"""
        return toolkit.port_check(host, port, timeout)
    
    def http_check(url: str) -> dict:
        """Kiểm tra HTTP"""
        return toolkit.http_check(url)
    
    # Tạo agents
    assistant = AssistantAgent(
        name="NetworkAssistant",
        llm_config=llm_config,
        system_message=(
            "You are a network diagnostics assistant. "
            "Use the available tools to diagnose network connectivity. "
            "Provide clear summaries of findings. "
            "Reply TERMINATE when done."
        )
    )
    
    user_proxy = UserProxyAgent(
        name="User",
        human_input_mode="NEVER",
        code_execution_config=False,
        max_consecutive_auto_reply=10,
        is_termination_msg=lambda msg: "TERMINATE" in (msg.get("content") or "")
    )
    
    # Đăng ký tools
    print("\n[*] Đăng ký tools cho assistant...\n")
    
    register_function(
        ping_host,
        caller=assistant,
        executor=user_proxy,
        name="ping_host",
        description="Ping a host to check connectivity"
    )
    
    register_function(
        dns_lookup,
        caller=assistant,
        executor=user_proxy,
        name="dns_lookup",
        description="Lookup DNS to resolve hostname to IP"
    )
    
    register_function(
        port_check,
        caller=assistant,
        executor=user_proxy,
        name="port_check",
        description="Check if a specific port is open"
    )
    
    register_function(
        http_check,
        caller=assistant,
        executor=user_proxy,
        name="http_check",
        description="Check HTTP endpoint"
    )
    
    # Bắt đầu hội thoại
    print("[*] Bắt đầu chẩn đoán mạng...\n")
    
    user_proxy.initiate_chat(
        assistant,
        message="Diagnose connectivity to google.com. Check DNS, ping, and port 80/443."
    )
    
    print("\n" + "="*60)
    print("✓ Chẩn đoán hoàn thành")
    print("="*60)


if __name__ == "__main__":
    main()

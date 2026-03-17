# Lab 11.2: AutoGen - Multi-Agent Conversation

## Mục đích

Thực hành 3 loại AutoGen pattern:

1. **Two-agent chat**: Assistant + UserProxy
2. **Group chat**: Manager điều hành 3+ agents (Planner, Coder, Critic, Reporter)
3. **Với network tools**: Dùng hàm mạng để agent có khả năng thực tế

## Cấu trúc file

```
lab_11_2_autogen/
├── Lab_11_2_AutoGen.ipynb       (file nộp chính)
├── README.md                    (file này)
├── requirements.txt
└── code/
    ├── 1_two_agent_simple.py
    ├── 2_two_agent_with_tools.py
    ├── 3_group_chat.py
    └── network_helpers.py
```

## 🚀 Chạy

### Ưu tiên: mở notebook

```bash
pip install -r requirements.txt
```

Sau đó mở `Lab_11_2_AutoGen.ipynb` trong VS Code/Jupyter và chạy lần lượt từng cell.

### Bài 1: Two-agent chat đơn giản (.py optional)

```bash
pip install -r requirements.txt
python code/1_two_agent_simple.py
```

**Output**: Xem 2 agent hội thoại về bài toán Fibonacci

### Bài 2: Two-agent với network tools (.py optional)

```bash
python code/2_two_agent_with_tools.py
```

**Output**: Agent sử dụng hàm ping, dns lookup để chẩn đoán mạng

### Bài 3: Group chat (.py optional)

```bash
python code/3_group_chat.py
```

**Output**: 4 agents làm việc cùng nhau: Planner → Coder → Critic → Reporter

## 📝 Concepts

### Two-Agent Pattern

```python
assistant = AssistantAgent(
    name="Assistant",
    llm_config={"config_list": [...]},
    system_message="..."  # Vai trò
)

user_proxy = UserProxyAgent(
    name="User_Proxy",
    human_input_mode="NEVER",   # Không hỏi con người
    code_execution_config={...}
)

user_proxy.initiate_chat(assistant, message="Task gì đó")
```

### Group Chat Pattern

```python
group_chat = GroupChat(
    agents=[user_proxy, planner, coder, critic],
    messages=[],
    max_round=10,
    speaker_selection_method="round_robin"  # Hoặc "auto"
)

manager = GroupChatManager(groupchat=group_chat, llm_config=llm_config)
user_proxy.initiate_chat(manager, message="Task")
```

### Termination

- Phải có điều kiện dừng, tránh vòng lặp vô hạn
- Thường là `is_termination_msg=lambda msg: "TERMINATE" in msg.get("content", "")`

## 📚 Tasks

1. **Bài 1**: Chạy notebook `Lab_11_2_AutoGen.ipynb`, viết output vào file log
2. **Bài 2**: Chạy phần network tools với target `example.com`
3. **Bài 3**: Chạy phần group chat và xem 4 agents hội thoại
4. **Challenge**: Thêm `ErrorHandlerAgent` vào group chat để catch lỗi

## 💡 Lưu ý

- `register_function()` dùng để đăng ký tools mà agent có thể gọi
- `max_consecutive_auto_reply` tránh agent tự nói vô hạn
- Group chat với `"auto"` speaker selection thì thông minh hơn `"round_robin"`

## 🔗 Resources

- [AutoGen Docs](https://microsoft.github.io/autogen/)
- [Group Chat](https://microsoft.github.io/autogen/docs/reference/groupchat/)

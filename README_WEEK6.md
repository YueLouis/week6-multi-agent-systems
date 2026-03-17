# Week 6: Multi-Agent Systems (Advanced) - 综合指南

## 📚 Tổng quan tuần 6

Tuần 6 tập trung vào **xây dựng hệ thống AI agents phức tạp để self-automate pentest**, tương tự như một team security thực tế.

### 🎯 Mục tiêu cuối tuần

- ✅ Hiểu LangGraph (state graph, conditional routing, checkpoint)
- ✅ Sử dụng AutoGen (two-agent, group chat)
- ✅ Thiết kế CrewAI (role-based teams)
- ✅ Xây dựng multi-agent pentest system hoàn chỉnh
- ✅ Biết về ethi+pháp lý security testing

---

## 📂 Cấu trúc lab

```
Buổi 11/
├── lab_11_1_langgraph/        # Session 11 - Phần 1
│   ├── Lab_11_1_LangGraph.ipynb
│   ├── code/
│   │   ├── 1_hello_langgraph.py
│   │   └── 2_network_diagnostic.py
│   └── README.md
│
├── lab_11_2_autogen/          # Session 11 - Phần 2
│   ├── Lab_11_2_AutoGen.ipynb
│   ├── code/
│   │   ├── 1_two_agent_simple.py
│   │   ├── 2_two_agent_with_tools.py
│   │   ├── 3_group_chat.py
│   │   └── network_helpers.py
│   └── README.md
│
└── lab_12_pentest/            # Session 12 - Pentest System
    ├── Lab_12_Pentest.ipynb
    ├── code/
    │   ├── 1_recon_agent.py
    │   ├── 2_analysis_agent.py
    │   ├── 3_exploit_agent.py
    │   ├── 4_reporter_agent.py
    │   ├── 5_full_system.py
    │   └── security_helpers.py
    └── README.md
```

---

## 🚀 Chạy nhanh (Quick Start)

### Lab 11.1: LangGraph

```bash
cd lab_11_1_langgraph
pip install -r requirements.txt

# Ưu tiên mở notebook
# Lab_11_1_LangGraph.ipynb

# Nếu cần chạy file code riêng
python code/1_hello_langgraph.py
python code/2_network_diagnostic.py
```

**Mục đích**:

- Hiểu state, nodes, edges, conditional routing
- Lưu checkpoint để resume sau

**Output**:

- Sơ đồ mermaid của workflow
- Báo cáo diagnostic DNS → Ping → Services → Analysis

---

### Lab 11.2: AutoGen

```bash
cd lab_11_2_autogen
pip install -r requirements.txt

# Ưu tiên mở notebook
# Lab_11_2_AutoGen.ipynb

# Nếu cần chạy file code riêng
python code/1_two_agent_simple.py
python code/2_two_agent_with_tools.py
python code/3_group_chat.py
```

**Mục đích**:

- Hiểu two-agent pattern (Assistant + UserProxy)
- Dùng GroupChat để orchestrate nhiều agents
- Đăng ký tools cho agents

**Output**:

- Hội thoại giữa agents (xem agent làm việc)
- Kết quả chẩn đoán mạng

---

### Lab 12: Multi-Agent Pentesting System

```bash
cd lab_12_pentest
pip install -r requirements.txt

# Ưu tiên mở notebook
# Lab_12_Pentest.ipynb

# Chạy từng agent riêng nếu cần
python code/1_recon_agent.py       # Recon phase
python code/2_analysis_agent.py    # Analysis phase
python code/3_exploit_agent.py     # Exploit phase (safe)
python code/4_reporter_agent.py    # Report generation

# Chạy toàn bộ hệ thống
python code/5_full_system.py
```

**Mục đích**:

- Ghép 4 agents thành pipeline pentest
- Recon → Analysis → Exploit → Report
- Hiểu workflow automation trong security

**Output**:

- Báo cáo pentest chuyên nghiệp (markdown)
- Vulnerability list + CVSS scores
- Recommendations

---

## 📖 Lý thuyết chính (Quick Reference)

### 1️⃣ LangGraph

**State Graph** = workflow dengan trạng thái

```python
class MyState(TypedDict):
    target: str
    findings: Dict
    phase: str

# Node = function xử lý
def my_node(state: MyState) -> dict:
    return {"findings": {...}}

# Edge = đường đi
workflow.add_edge(START, "node1")
workflow.add_conditional_edges("node1", routing_func, {...})
```

**Concepts**:

- **State**: Shared data qua workflow
- **Node**: Function xử lý
- **Edge**: Đường đi (bắt buộc hoặc conditional)
- **Checkpoint**: Lưu state để resume

---

### 2️⃣ AutoGen

**Two-Agent Pattern**:

```python
assistant = AssistantAgent(name="...", llm_config={...})
user_proxy = UserProxyAgent(name="...", human_input_mode="NEVER")
register_function(tool_func, caller=assistant, executor=user_proxy)
user_proxy.initiate_chat(assistant, message="...")
```

**Group Chat Pattern**:

```python
group_chat = GroupChat(agents=[...], max_round=10)
manager = GroupChatManager(groupchat=group_chat, llm_config={...})
user_proxy.initiate_chat(manager, message="...")
```

**Key Config**:

- `human_input_mode="NEVER"` → Không hỏi con người
- `max_consecutive_auto_reply` → Tránh vòng lặp
- `is_termination_msg` → Điều kiện dừng

---

### 3️⃣ CrewAI (Conceptual)

**Role-Based Teams**:

```python
# Mỗi agent có role, goal, backstory
agent = Agent(role="Recon Specialist", goal="...", backstory="...")

# Mỗi task có input/output rõ ràng
task = Task(description="...", expected_output="...", agent=agent)

# Crew = group of agents làm nhiều tasks theo sequence
crew = Crew(agents=[...], tasks=[...], process=ProcessType.SEQUENTIAL)
```

---

### 4️⃣ Penetration Testing Methodology

**5 Bước chuẩn**:

1. **Reconnaissance**: OSINT, DNS, WHOIS
2. **Scanning**: Port scan, service enumeration
3. **Vulnerability Assessment**: CVE lookup, CVSS scoring
4. **Exploitation** (Controlled): Safe PoC only
5. **Reporting**: Executive summary + recommendations

**Risk Scoring (CVSS)**:

- 9.0-10.0: CRITICAL → Patch immediately
- 7.0-8.9: HIGH → Schedule urgently
- 4.0-6.9: MEDIUM → Plan fix
- 0.1-3.9: LOW → Monitor

---

### 5️⃣ Ethical & Legal

**Golden Rules**:

- ✅ Written authorization (REQUIRED)
- ✅ Defined scope + timeline
- ✅ Emergency contact
- ✅ No destructive actions
- ✅ Responsible disclosure
- ❌ KHÔNG: Production without permission
- ❌ KHÔNG: Third-party systems
- ❌ KHÔNG: Public infrastructure

**Authorization Checklist**:

```
□ Client signature
□ Scope defined (in/out)
□ Time window (start/end)
□ Allowed techniques
□ Prohibited techniques
□ Emergency contact
□ Data handling plan
```

---

## 💡 Bài tập + Challenge

### Bài tập trong lab

#### Lab 11.1 (LangGraph)

1. Chạy `Lab_11_1_LangGraph.ipynb`, vẽ sơ đồ mermaid
2. Chạy phần network diagnostic trên `example.com`
3. **Challenge**: Thêm 1 node mới là `security_check` (kiểm tra security headers)

#### Lab 11.2 (AutoGen)

1. Chạy 2-agent simple: AI giải Fibonacci
2. Chạy 2-agent with tools: AI chẩn đoán mạng
3. Chạy group chat: 5 agents hội thoại
4. **Challenge**: Thêm ErrorHandler agent

#### Lab 12 (Pentesting)

1. Chạy từng agent: Recon → Analysis → Exploit → Report
2. Chạy `code/5_full_system.py` trên `localhost`
3. Kiểm tra `pentest_report_*.md`
4. **Challenge**: Thêm network segmentation check

---

## 🎓 Learning Path

### Nếu bạn muốn hiểu sâu **LangGraph**

→ Tập trung vào lab 11.1, chú ý:

- State design (phải suy nghĩ trước)
- Conditional routing logic
- Checkpoint/resume mechanism

### Nếu bạn muốn nắm **AutoGen**

→ Làm lab 11.2 (tất cả 3 bài):

- Two-agent → Group chat → Tool registration
- Observe agent interaction
- Termination conditions

### Nếu bạn muốn làm **Pentest System**

→ Focus vào lab 12:

- Mỗi agent 1 trách nhiệm (separation of concerns)
- Standard output format (JSON/Dict)
- Professional reporting

### Nếu bạn quan tâm **Ethics**

→ Hiểu:

- Authorization is non-negotiable
- SafetyGuard pattern
- Audit logging

---

## 🧪 Testing Recommendations

### Authorized Test Targets

✅ `example.com` - Safe, widely used
✅ `scanme.nmap.org` - Official nmap test target
✅ `testphp.vulnweb.com` - Designed for testing
✅ `localhost` - Your own machine
✅ Lab VMs (Metasploitable, DVWA)

### Forbidden

❌ `google.com`, `facebook.com`, v.v.
❌ Production systems (unless authorized)
❌ Third-party infrastructure
❌ Without explicit written permission

---

## 📊 Ngôn ngữ & Tool Stacks

| Component | Technology |
|-----------|-----------|
| State Graphs | LangGraph (LangChain ecosystem) |
| Agent Orchestration | AutoGen (Microsoft) |
| Team Coordination | CrewAI (conceptual) |
| Network Tools | Python socket, ping, DNS |
| Vulnerability DB | CVE/NVD (simplified in lab) |
| Reporting | Markdown |
| Safety | Custom SafetyGuard class |

---

## 🔍 Debugging Tips

### If agents not responding

- Check `llm_config` → API key + endpoint
- Verify `max_consecutive_auto_reply` limit
- Check termination condition

### If workflow stuck

- Verify conditional routing function returns valid keys
- Check state structure matches TypedDict
- Add print statements in nodes

### If tools not working

- Verify function signature matches registration
- Check network connectivity (ping test)
- Add try/except with logging

---

## 📚 Resources

**Official Docs**:

- [LangGraph](https://langchain-ai.github.io/langgraph/)
- [AutoGen](https://microsoft.github.io/autogen/)
- [CrewAI](https://docs.crewai.com/)

**Security References**:

- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework/)
- [OWASP Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)
- [PTES (Pentesting Execution Standard)](http://www.pentest-standard.org/)
- [CVE Database](https://cve.mitre.org/)
- [CVSS Calculator](https://www.first.org/cvss/calculator/3.1)

---

## ✅ Completion Checklist

- [ ] Lab 11.1 hello world chạy được
- [ ] Lab 11.1 workflow chạy trên example.com
- [ ] Lab 11.2 three scripts chạy hết
- [ ] Lab 11.2 group chat hoạt động
- [ ] Lab 12 mỗi agent chạy riêng
- [ ] Lab 12 `code/5_full_system.py` tạo được báo cáo
- [ ] Hiểu sự khác biệt giữa LangGraph vs AutoGen
- [ ] Biết authorization requirement
- [ ] Challenge/bonus tasks hoàn thành

---

## 🤔 FAQs

**Q: Tại sao phải có authorization?**
A: Vì bất kỳ test mạng nào mà không được phép đều là illegal (violation of CFAA, GDPR, v.v.)

**Q: Có thể dùng ngoài lab không?**
A: Chỉ trên hệ thống bạn sở hữu hoặc có written permission chi tiết

**Q: Workflow này có thể áp dụng cho gì?**
A: Bất kỳ automation workflow: CI/CD pipelines, data processing, chatbot orchestration...

**Q: CrewAI vs AutoGen vs LangGraph?**
A:

- **LangGraph**: Best for complex state + workflow
- **AutoGen**: Best for agent conversation + collaboration
- **CrewAI**: Best for role-defined teams

---

**Happy learning! 🚀** Các em hỏi mọi lúc nếu gặp issue nhé!

# Lab 11.1: LangGraph - Stateful Multi-Step Workflow

## Mục đích

Thực hành thiết kế workflow có trạng thái (stateful) dùng LangGraph:

- Tạo state graph với các node xử lý tuần tự
- Dùng conditional edge để rẽ nhánh logic
- Lưu checkpoint để resume nếu bị gián đoạn

## Cấu trúc file

```
lab_11_1_langgraph/
├── Lab_11_1_LangGraph.ipynb   (file nộp chính)
├── README.md                  (file này)
├── requirements.txt           (dependencies)
├── graph.png                  (hình minh họa)
└── code/
    ├── 1_hello_langgraph.py
    └── 2_network_diagnostic.py
```

## 1️⃣ Mở notebook

```bash
pip install -r requirements.txt
```

Sau đó mở `Lab_11_1_LangGraph.ipynb` trong VS Code/Jupyter và chạy từng cell từ trên xuống.

## 2️⃣ Chạy tutorial cơ bản bằng file .py (optional)

```bash
pip install -r requirements.txt
python code/1_hello_langgraph.py
```

**Output**: Thấy sơ đồ graph và kết quả invoke state

## 3️⃣ Chạy network diagnostic (full workflow, optional)

```bash
pip install -r requirements.txt
python code/2_network_diagnostic.py
```

**Output**:

- Báo cáo diagnostic DNS → Ping → Service scan → Analysis
- Lưu checkpoint để có thể resume

## Concepts cần nắm

### State

```python
class DiagnosticState(TypedDict):
    target: str           # Mục tiêu scan
    phase: str           # Ở bước nào (dns/connectivity/services/analysis)
    findings: Dict       # Kết quả tìm được
    errors: List[str]    # Lỗi
    iteration: int       # Lần lặp
```

### Node

- Hàm xử lý nhận state và trả về dict cập nhật state
- Mỗi node = 1 trách nhiệm (dns check, ping test, v.v.)

### Edge

- `add_edge(from, to)` → Đường đi bắt buộc
- `add_conditional_edges(from, routing_func, {option→to, ...})` → Rẽ nhánh theo logic

### Checkpoint

```python
memory = MemorySaver()
graph = workflow.compile(checkpointer=memory)
# Có thể invoke lại với cùng thread_id để resume
```

## 📝 Tasks

1. **Bài 1**: Chạy notebook `Lab_11_1_LangGraph.ipynb`, viết ra sơ đồ mermaid của graph
2. **Bài 2**: Chạy phần network diagnostic trong notebook trên `example.com`
3. **Bài 3 (Challenge)**: Thêm 1 node mới là `security_check` (kiểm tra port 80/443 có bật flags security headers)

## 💡 Gợi ý

- Dùng `app.get_graph().draw_mermaid_png()` để vẽ sơ đồ
- Để debug, thêm `print()` trong mỗi node
- Lưu findings dần dần, không xóa cũ

## 🔗 Resources

- [LangGraph Docs](https://langchain-ai.github.io/langgraph/)
- [State Management](https://langchain-ai.github.io/langgraph/concepts/agentic_concepts/#state)

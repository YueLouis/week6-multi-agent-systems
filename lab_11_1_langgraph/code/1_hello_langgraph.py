"""
Lab 11.1.1: LangGraph - Hello World
Mục đích: Hiểu cơ bản về state, node, edge
"""

from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages


# ============ 1. DEFINE STATE ============
class GreetingState(TypedDict):
    """Trạng thái của workflow"""
    name: str
    message: str


# ============ 2. DEFINE NODES ============
def greeting_node(state: GreetingState) -> dict:
    """Node 1: Tạo lời chào"""
    greeting = f"Xin chào {state['name']}!"
    print(f"[NODE 1] {greeting}")
    return {"message": greeting}


def compliment_node(state: GreetingState) -> dict:
    """Node 2: Thêm lời khen"""
    compliment = state['message'] + " Bạn đang học LangGraph rất tốt! 🚀"
    print(f"[NODE 2] {compliment}")
    return {"message": compliment}


def closing_node(state: GreetingState) -> dict:
    """Node 3: Kết thúc"""
    final = state['message'] + " Hẹn gặp lại!"
    print(f"[NODE 3] {final}")
    return {"message": final}


# ============ 3. BUILD GRAPH ============
workflow = StateGraph(GreetingState)

# Thêm nodes
workflow.add_node("greet", greeting_node)
workflow.add_node("compliment", compliment_node)
workflow.add_node("closing", closing_node)

# Thêm edges (đường đi)
workflow.add_edge(START, "greet")      # Bắt đầu → greeting
workflow.add_edge("greet", "compliment")    # greeting → compliment
workflow.add_edge("compliment", "closing")  # compliment → closing
workflow.add_edge("closing", END)           # closing → kết thúc

# Compile graph
app = workflow.compile()


# ============ 4. VISUALIZE & RUN ============
if __name__ == "__main__":
    print("="*60)
    print("LangGraph Hello World - Tuần 6 Lab 11.1")
    print("="*60)
    
    # Hiển thị sơ đồ (nếu có thư viện)
    try:
        from PIL import Image
        import io
        
        graph_png = app.get_graph().draw_mermaid_png()
        print("\n✓ Sơ đồ graph đã được tạo (graph.png)")
        with open("graph.png", "wb") as f:
            f.write(graph_png)
    except Exception as e:
        print(f"\n⚠ Không thể vẽ graph: {e}")
        print("Mermaid mermaid graph:\n")
        print(app.get_graph().draw_mermaid())
    
    # Invoke workflow
    print("\n" + "="*60)
    print("Chạy workflow:")
    print("="*60 + "\n")
    
    initial_state = {
        "name": "Tín",
        "message": ""
    }
    
    result = app.invoke(initial_state)
    
    print("\n" + "="*60)
    print("✓ Kết quả cuối cùng:")
    print("="*60)
    print(result["message"])

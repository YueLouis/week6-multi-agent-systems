"""
Lab 11.1.2: LangGraph Network Diagnostic Workflow
Mục đích: Thực hành conditional routing và checkpoint
"""

import socket
import subprocess
from typing import TypedDict, Dict, Any, Optional, List
from datetime import datetime
from langgraph.graph import StateGraph, END, START
from langgraph.checkpoint.memory import MemorySaver


# ============ 1. DEFINE STATE ============
class DiagnosticState(TypedDict):
    """Trạng thái workflow diagnostic"""
    target: str
    phase: str  # "init", "dns", "connectivity", "services", "analysis", "complete"
    findings: Dict[str, Any]
    errors: List[str]
    iteration: int
    final_report: Optional[str]


# ============ 2. DEFINE NODES ============
def initialize_node(state: DiagnosticState) -> dict:
    """Khởi tạo workflow"""
    print(f"\n{'='*50}")
    print(f"🔍 Bắt đầu diagnostic cho: {state['target']}")
    print(f"{'='*50}")
    
    return {
        "phase": "dns",
        "findings": {
            "target": state["target"],
            "start_time": datetime.now().isoformat()
        },
        "errors": [],
        "iteration": 0
    }


def dns_check_node(state: DiagnosticState) -> dict:
    """Kiểm tra DNS"""
    print("\n📡 Bước 1: Kiểm tra DNS")
    
    target = state["target"]
    findings = {}
    
    try:
        # DNS lookup
        ip = socket.gethostbyname(target)
        findings["dns_resolved_ip"] = ip
        findings["dns_success"] = True
        print(f"   ✓ Resolved {target} → {ip}")
    except socket.gaierror as e:
        print(f"   ✗ DNS failed: {e}")
        findings["dns_success"] = False
        findings["dns_error"] = str(e)
    
    return {
        "phase": "connectivity",
        "findings": findings,
        "iteration": state["iteration"] + 1
    }


def connectivity_check_node(state: DiagnosticState) -> dict:
    """Kiểm tra kết nối (ping)"""
    print("\n🔗 Bước 2: Kiểm tra kết nối (ping)")
    
    target = state["findings"].get("dns_resolved_ip", state["target"])
    findings = {}
    
    try:
        # Ping test (Windows: ping -n 4, Unix: ping -c 4)
        param = "-n" if subprocess.os.name == "nt" else "-c"
        result = subprocess.run(
            ["ping", param, "4", target],
            capture_output=True,
            timeout=10
        )
        
        if result.returncode == 0:
            print(f"   ✓ Host {target} reachable")
            findings["ping_success"] = True
        else:
            print(f"   ✗ Host {target} unreachable")
            findings["ping_success"] = False
            
    except Exception as e:
        print(f"   ✗ Ping error: {e}")
        findings["ping_success"] = False
    
    return {
        "phase": "services",
        "findings": findings,
        "iteration": state["iteration"] + 1
    }


def service_check_node(state: DiagnosticState) -> dict:
    """Port scanning - kiểm tra port phổ biến"""
    print("\n🔍 Bước 3: Quét port")
    
    target = state["findings"].get("dns_resolved_ip", state["target"])
    findings = {"open_ports": []}
    
    # Common ports
    ports = [21, 22, 80, 443, 3306, 5432]
    
    for port in ports:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(2)
            result = sock.connect_ex((target, port))
            sock.close()
            
            if result == 0:
                findings["open_ports"].append(port)
                service = {21: "FTP", 22: "SSH", 80: "HTTP", 443: "HTTPS", 
                          3306: "MySQL", 5432: "PostgreSQL"}.get(port, "?")
                print(f"   ✓ Port {port:5d} OPEN ({service})")
            
        except Exception as e:
            pass
    
    if not findings["open_ports"]:
        print(f"   (Không tìm thấy port mở)")
    
    return {
        "phase": "analysis",
        "findings": findings,
        "iteration": state["iteration"] + 1
    }


def analysis_node(state: DiagnosticState) -> dict:
    """Phân tích kết quả"""
    print("\n🧠 Bước 4: Phân tích")
    
    findings = state["findings"]
    dns_ok = findings.get("dns_success", False)
    ping_ok = findings.get("ping_success", False)
    open_ports = findings.get("open_ports", [])
    
    # Đánh giá rủi ro
    risk_level = "Low"
    if not dns_ok:
        risk_level = "Info"
    elif not ping_ok:
        risk_level = "Medium"
    elif open_ports:
        risk_level = "Medium" if len(open_ports) <= 2 else "High"
    
    analysis = {
        "dns_reachable": dns_ok,
        "ping_reachable": ping_ok,
        "open_port_count": len(open_ports),
        "risk_level": risk_level
    }
    
    print(f"   • DNS: {'✓' if dns_ok else '✗'}")
    print(f"   • Ping: {'✓' if ping_ok else '✗'}")
    print(f"   • Ports mở: {len(open_ports)}")
    print(f"   • Mức rủi ro: {risk_level}")
    
    return {
        "phase": "report",
        "findings": analysis,
        "iteration": state["iteration"] + 1
    }


def report_node(state: DiagnosticState) -> dict:
    """Tạo báo cáo cuối cùng"""
    print("\n📝 Bước 5: Tạo báo cáo")
    
    findings = state["findings"]
    
    report = f"""
# Network Diagnostic Report

## Target: {findings.get('target', 'Unknown')}

## Results
- DNS Resolution: {'✓ Success' if findings.get('dns_reachable') else '✗ Failed'}
- Ping Test: {'✓ Reachable' if findings.get('ping_reachable') else '✗ Unreachable'}
- Open Ports: {findings.get('open_port_count', 0)}
- Risk Level: **{findings.get('risk_level', 'Unknown')}**

## Time
- Generated: {datetime.now().isoformat()}
"""
    
    print(f"   ✓ Báo cáo đã tạo")
    
    return {
        "phase": "complete",
        "final_report": report
    }


# ============ 3. CONDITIONAL ROUTING ============
def dns_routing(state: DiagnosticState) -> str:
    """Quyết định tiếp tục hay bỏ qua nếu DNS fail"""
    if not state["findings"].get("dns_success", False):
        return "analysis"  # Skip vào phân tích nếu DNS fail
    return "continue"


def connectivity_routing(state: DiagnosticState) -> str:
    """Quyết định tiếp tục hay bỏ qua nếu ping fail"""
    if not state["findings"].get("ping_success", False):
        return "analysis"  # Skip vào phân tích nếu ping fail
    return "continue"


# ============ 4. BUILD GRAPH ============
workflow = StateGraph(DiagnosticState)

# Add nodes
workflow.add_node("initialize", initialize_node)
workflow.add_node("dns_check", dns_check_node)
workflow.add_node("connectivity_check", connectivity_check_node)
workflow.add_node("service_check", service_check_node)
workflow.add_node("analysis", analysis_node)
workflow.add_node("report", report_node)

# Add edges
workflow.add_edge(START, "initialize")
workflow.add_edge("initialize", "dns_check")

# Conditional: DNS → Connectivity hoặc → Analysis
workflow.add_conditional_edges(
    "dns_check",
    dns_routing,
    {
        "continue": "connectivity_check",
        "analysis": "analysis"
    }
)

# Conditional: Connectivity → Services hoặc → Analysis
workflow.add_conditional_edges(
    "connectivity_check",
    connectivity_routing,
    {
        "continue": "service_check",
        "analysis": "analysis"
    }
)

# Services → Analysis (luôn đi)
workflow.add_edge("service_check", "analysis")

# Analysis → Report
workflow.add_edge("analysis", "report")

# Report → End
workflow.add_edge("report", END)

# Compile với checkpointer
memory = MemorySaver()
app = workflow.compile(checkpointer=memory)


# ============ 5. MAIN ============
if __name__ == "__main__":
    print("="*60)
    print("Network Diagnostic Workflow - Lab 11.1")
    print("="*60)
    
    # Invoke diagnostic
    # Của em Tín 🚀
    initial_state = {
        "target": "example.com",  # Thay bằng target khác
        "phase": "init",
        "findings": {},
        "errors": [],
        "iteration": 0,
        "final_report": None
    }
    
    config = {"configurable": {"thread_id": "diagnostic_1"}}
    result = app.invoke(initial_state, config)
    
    # In báo cáo
    print("\n" + "="*60)
    print("FINAL REPORT")
    print("="*60)
    print(result.get("final_report", "No report generated"))

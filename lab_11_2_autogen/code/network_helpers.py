"""
Network helper functions để dùng với AutoGen
"""

import socket
import subprocess
import json
from typing import Dict, Any


class NetworkToolkit:
    """Bộ công cụ mạng để agent sử dụng"""
    
    @staticmethod
    def ping_host(host: str, count: int = 4) -> Dict[str, Any]:
        """Ping một host"""
        try:
            param = "-n" if subprocess.os.name == "nt" else "-c"
            result = subprocess.run(
                ["ping", param, str(count), host],
                capture_output=True,
                timeout=10,
                text=True
            )
            
            return {
                "host": host,
                "success": result.returncode == 0,
                "output": result.stdout if result.returncode == 0 else result.stderr,
                "status": "Reachable" if result.returncode == 0 else "Unreachable"
            }
        except Exception as e:
            return {
                "host": host,
                "success": False,
                "error": str(e)
            }
    
    @staticmethod
    def dns_lookup(hostname: str) -> Dict[str, Any]:
        """Lookup DNS"""
        try:
            ip = socket.gethostbyname(hostname)
            return {
                "hostname": hostname,
                "ip_address": ip,
                "success": True
            }
        except socket.gaierror as e:
            return {
                "hostname": hostname,
                "success": False,
                "error": f"DNS resolution failed: {e}"
            }
    
    @staticmethod
    def port_check(host: str, port: int, timeout: int = 5) -> Dict[str, Any]:
        """Kiểm tra port có mở không"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(timeout)
            result = sock.connect_ex((host, port))
            sock.close()
            
            is_open = result == 0
            return {
                "host": host,
                "port": port,
                "is_open": is_open,
                "status": "OPEN" if is_open else "CLOSED"
            }
        except Exception as e:
            return {
                "host": host,
                "port": port,
                "is_open": False,
                "error": str(e)
            }
    
    @staticmethod
    def http_check(url: str) -> Dict[str, Any]:
        """Kiểm tra HTTP endpoint"""
        try:
            import requests
            response = requests.get(url, timeout=10)
            return {
                "url": url,
                "status_code": response.status_code,
                "success": response.status_code < 400,
                "headers": dict(response.headers)
            }
        except Exception as e:
            return {
                "url": url,
                "success": False,
                "error": str(e)
            }


# Tạo instance global
toolkit = NetworkToolkit()

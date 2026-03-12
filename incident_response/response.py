import os

def isolate_endpoint(ip_address):
    os.system(f"sudo ufw deny from {ip_address}")
    return f"Endpoint {ip_address} isolated."

def block_suspicious_ip(ip_address):
    os.system(f"sudo iptables -A INPUT -s {ip_address} -j DROP")
    return f"Suspicious IP {ip_address} blocked."

def incident_response(event):
    if event['type'] == 'ransomware':
        return isolate_endpoint(event['ip'])
    elif event['type'] == 'phishing':
        return block_suspicious_ip(event['ip'])
    else:
        return "Alert admin for manual review."
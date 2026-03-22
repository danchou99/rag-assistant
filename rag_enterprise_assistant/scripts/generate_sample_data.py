import os
import csv
import sys

# Ensure directories exist relative to the project root
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(PROJECT_ROOT)

def create_dirs():
    os.makedirs(os.path.join(PROJECT_ROOT, "data/manuals"), exist_ok=True)
    os.makedirs(os.path.join(PROJECT_ROOT, "data/tickets"), exist_ok=True)
    os.makedirs(os.path.join(PROJECT_ROOT, "data/logs"), exist_ok=True)

def generate_manuals():
    manuals = {
        "VPN_Setup_Guide.md": "# VPN Setup Guide\n\nTo connect to the corporate VPN, use the AnyConnect client. Enter the gateway address `vpn.enterprise.com`. If you get error 412, it means your certificate is expired.\n\n## Troubleshooting\nFor expired certificates, visit `tools.enterprise.com/certs` and request a renewal.",
        "HR_Policies_2024.md": "# Remote Work Policy\n\nEmployees are allowed to work remotely up to 3 days a week. Core hours are 10 AM to 3 PM. Equipment allowances are up to $500 per year for ergonomic furniture.",
        "DB_Architecture.md": "# Database Architecture\n\nOur primary databases use PostgreSQL. User data is partitioned by region (US-East, EU-Central). Read replicas are scaled automatically based on load."
    }
    
    for filename, content in manuals.items():
        with open(os.path.join(PROJECT_ROOT, "data/manuals", filename), "w", encoding="utf-8") as f:
            f.write(content)

def generate_tickets():
    tickets = [
        {"ticket_id": "INC-1001", "title": "Cannot access VPN", "description": "Getting error 412 when trying to connect to vpn.enterprise.com", "status": "resolved", "resolution": "Renewed user certificate."},
        {"ticket_id": "INC-1002", "title": "DB Query slow", "description": "The users API is taking 5 seconds to load.", "status": "open", "resolution": ""},
        {"ticket_id": "INC-1003", "title": "Chair request", "description": "Can I get an ergonomic chair for my home office?", "status": "resolved", "resolution": "Approved $300 expense."}
    ]
    with open(os.path.join(PROJECT_ROOT, "data/tickets/historical_tickets.csv"), "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["ticket_id", "title", "description", "status", "resolution"])
        writer.writeheader()
        writer.writerows(tickets)

def generate_logs():
    logs = [
        '[2024-03-22 10:15:00] ERROR [AuthService] Failed login attempt for user x@enterprise.com',
        '[2024-03-22 10:16:00] ERROR [AuthService] Failed login attempt for user x@enterprise.com',
        '[2024-03-22 10:17:00] WARN [AuthService] Account locked for user x@enterprise.com due to 5 failed attempts',
        '[2024-03-22 10:20:00] INFO [DBService] Auto-scaling read replica in US-East triggered.'
    ]
    with open(os.path.join(PROJECT_ROOT, "data/logs/system_logs.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(logs))

if __name__ == "__main__":
    print("Generating sample data...")
    create_dirs()
    generate_manuals()
    generate_tickets()
    generate_logs()
    print("Done generating logs, tickets, and manuals.")

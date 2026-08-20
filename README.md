# Network Packet Sniffer

A Python tool that captures and analyzes live network packets traveling over a network. Built using Scapy for learning network traffic monitoring, troubleshooting, and basic security analysis.

## What it does
- Captures live packets on your network interface
- Extracts source IP, destination IP, and protocol (TCP/UDP)
- Prints real-time traffic to the console

## Tech Used
- Python
- Scapy
- Npcap (Windows packet capture driver)

## How to run
1. Install dependencies: `pip install scapy`
2. Run as Administrator: `python sniffer.py`
3. Press CTRL+C to stop

## Note
Only run this on networks you own or have permission to monitor.

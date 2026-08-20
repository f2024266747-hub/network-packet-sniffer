from scapy.all import sniff, IP, TCP, UDP

def process_packet(packet):
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        proto = "OTHER"

        if TCP in packet:
            proto = "TCP"
        elif UDP in packet:
            proto = "UDP"

        print(f"Source: {src_ip:<15} -> Destination: {dst_ip:<15} | Protocol: {proto}")

print("Starting packet sniffer... Press CTRL+C to stop.")
sniff(prn=process_packet, store=False)
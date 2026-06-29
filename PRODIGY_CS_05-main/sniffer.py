from scapy.all import sniff, IP, TCP, UDP, Raw, conf

# Tell Scapy to use native Windows Layer 3 sockets so we don't need Npcap/WinPcap drivers
conf.L3socket = conf.L3socket6

def process_packet(packet):
    if packet.haslayer(IP):
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        proto = packet[IP].proto
        
        proto_name = "Other"
        if proto == 6:
            proto_name = "TCP"
        elif proto == 17:
            proto_name = "UDP"
            
        print(f"\n[+] New Packet: {src_ip} -> {dst_ip} | Protocol: {proto_name}")
        
        if packet.haslayer(Raw):
            payload = packet[Raw].load
            print(f"   Payload: {payload[:50]}")

if __name__ == "__main__":
    print("=========================================")
    print("   🌐 NETWORK PACKET ANALYZER (TASK 5)   ")
    print("=========================================")
    print("Status: Sniffing network packets (L3)... ")
    print("Instructions: Generate network traffic (e.g., browse a website).")
    print("Press Ctrl + C inside this terminal to stop.")
    print("=========================================")
    
    sniff(prn=process_packet, store=False)
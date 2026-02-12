from scapy.all import sniff, IP, TCP, UDP
from src.detection.ml_detection import predict_packet


def extract_features(pkt):

    features = {
        "packet_len": 0,
        "proto": 0,
        "src_port": 0,
        "dst_port": 0
    }

    src_ip = "unknown"
    dst_ip = "unknown"

    if pkt.haslayer(IP):
        src_ip = pkt[IP].src
        dst_ip = pkt[IP].dst
        features["packet_len"] = pkt[IP].len
        features["proto"] = pkt[IP].proto

    if pkt.haslayer(TCP):
        features["src_port"] = pkt[TCP].sport
        features["dst_port"] = pkt[TCP].dport

    elif pkt.haslayer(UDP):
        features["src_port"] = pkt[UDP].sport
        features["dst_port"] = pkt[UDP].dport

    return features, src_ip, dst_ip


def process_packet(pkt):

    features, src_ip, dst_ip = extract_features(pkt)

    print(f"\nPacket: {src_ip} → {dst_ip}")
    print("Features:", features)

    predict_packet(features, src_ip, dst_ip)


def start_sniffing():
    print("AI Real-Time Intrusion Detection Running...")
    sniff(filter="ip", prn=process_packet, store=False)

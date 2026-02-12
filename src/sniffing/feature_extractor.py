from scapy.layers.inet import IP, TCP, UDP

def extract_features(packet):
    features = {}

    if packet.haslayer(IP):
        ip_layer = packet[IP]
        features["src_ip"] = ip_layer.src
        features["dst_ip"] = ip_layer.dst
        features["packet_len"] = ip_layer.len
        features["proto"] = ip_layer.proto

    if packet.haslayer(TCP):
        tcp = packet[TCP]
        features["src_port"] = tcp.sport
        features["dst_port"] = tcp.dport
        features["tcp_flags"] = str(tcp.flags)

    elif packet.haslayer(UDP):
        udp = packet[UDP]
        features["src_port"] = udp.sport
        features["dst_port"] = udp.dport

    return features

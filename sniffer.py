from scapy.all import rdpcap

packets = rdpcap("capture.pcapng")

for packet in packets:

    print(packet.summary())
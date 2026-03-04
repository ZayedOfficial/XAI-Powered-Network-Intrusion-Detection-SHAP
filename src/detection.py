from scapy.all import sniff, IP, TCP, UDP
import pandas as pd
import numpy as np
import time
import joblib

class FeatureExtractor:
    """
    Extracts the 15 specific features from live network packets 
    as identified in the 16th ICCCNT 2025 research paper.
    """
    
    def __init__(self):
        # State to track flows (Simplified for real-time demo)
        self.flows = {} # Key: (src_ip, src_port, dst_ip, dst_port, protocol)
        
    def extract_features(self, packet):
        """Processes a single packet and updates/extracts flow features."""
        if not packet.haslayer(IP):
            return None
            
        # Key flow identifiers
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        protocol = packet[IP].proto
        src_port = packet.sport if packet.haslayer(TCP) or packet.haslayer(UDP) else 0
        dst_port = packet.dport if packet.haslayer(TCP) or packet.haslayer(UDP) else 0
        
        flow_key = (src_ip, src_port, dst_ip, dst_port, protocol)
        timestamp = packet.time
        pk_len = len(packet)
        
        # Initialize or update flow
        if flow_key not in self.flows:
            self.flows[flow_key] = {
                'start_time': timestamp,
                'last_time': timestamp,
                'fwd_pkts': 1,
                'bwd_pkts': 0,
                'fwd_len_total': pk_len,
                'bwd_len_total': 0,
                'pk_lens': [pk_len],
                'iat_list': [],
                'syn_flags': 1 if packet.haslayer(TCP) and packet[TCP].flags == 'S' else 0,
                'ack_flags': 1 if packet.haslayer(TCP) and packet[TCP].flags == 'A' else 0
            }
        else:
            flow = self.flows[flow_key]
            flow['fwd_pkts'] += 1
            flow['fwd_len_total'] += pk_len
            flow['pk_lens'].append(pk_len)
            flow['iat_list'].append(timestamp - flow['last_time'])
            flow['last_time'] = timestamp
            if packet.haslayer(TCP):
                if packet[TCP].flags == 'S': flow['syn_flags'] += 1
                if packet[TCP].flags == 'A': flow['ack_flags'] += 1
        
        # Construct the 15-feature vector (Paper Specs)
        flow_data = self.flows[flow_key]
        duration = (flow_data['last_time'] - flow_data['start_time']) * 1e6 # microseconds
        
        features = {
            ' Flow Duration': duration,
            ' Destination Port': dst_port,
            ' Total Fwd Packets': flow_data['fwd_pkts'],
            ' Total Backward Packets': flow_data['bwd_pkts'],
            'Flow Bytes/s': (flow_data['fwd_len_total'] + flow_data['bwd_len_total']) / (duration/1e6) if duration > 0 else 0,
            ' Flow Packets/s': (flow_data['fwd_pkts'] + flow_data['bwd_pkts']) / (duration/1e6) if duration > 0 else 0,
            ' Fwd Packet Length Mean': flow_data['fwd_len_total'] / flow_data['fwd_pkts'] if flow_data['fwd_pkts'] > 0 else 0,
            ' Bwd Packet Length Mean': 0.0, # Placeholder (needs backward flow matching)
            ' Flow IAT Mean': np.mean(flow_data['iat_list']) * 1e6 if flow_data['iat_list'] else 0,
            'Fwd IAT Total': np.sum(flow_data['iat_list']) * 1e6 if flow_data['iat_list'] else 0,
            'Bwd IAT Total': 0.0,
            ' Packet Length Mean': np.mean(flow_data['pk_lens']),
            ' Packet Length Std': np.std(flow_data['pk_lens']),
            ' SYN Flag Count': flow_data['syn_flags'],
            ' ACK Flag Count': flow_data['ack_flags']
        }
        
        return pd.DataFrame([features])

class RealTimeIDSHandler:
    """
    Implements real-time detection as per Scapy Algorithm 1 in paper:
    - Packet Sniffer (Scapy)
    - 15-feature extraction
    - Random Forest prediction
    - Alert logging
    """
    
    def __init__(self, model_path, scaler_path):
        self.model = joblib.load(model_path)
        self.scaler = joblib.load(scaler_path)
        self.extractor = FeatureExtractor()
        self.class_labels = ['Normal', 'DoS', 'Probe', 'R2L', 'U2R'] # Default mapping
        
    def _process_packet(self, packet):
        """Callback for Scapy sniff handle."""
        X = self.extractor.extract_features(packet)
        if X is not None:
            # Align features
            train_features = self.model.feature_names_in_ if hasattr(self.model, 'feature_names_in_') else X.columns
            X = X.reindex(columns=train_features, fill_value=0)
            
            # Predict
            X_scaled = self.scaler.transform(X)
            prediction = self.model.predict(X_scaled)
            probs = self.model.predict_proba(X_scaled)
            
            label_idx = np.argmax(probs) if isinstance(probs, list) else np.argmax(probs)
            pred_label = self.class_labels[label_idx] if label_idx < len(self.class_labels) else 'Unknown'
            
            if pred_label != 'Normal':
                print(f"ALERT: {pred_label} Attack Detected! Source: {packet[IP].src} -> Dest Port: {packet.dport}")

    def start_sniffing(self, interface=None, count=0):
        """Starts the real-time packet capture."""
        print(f"Starting Scapy IDS on interface: {interface if interface else 'Default'}")
        sniff(iface=interface, prn=self._process_packet, count=count, store=False)

if __name__ == "__main__":
    print(" Real-Time IDS Detection Module Loaded")

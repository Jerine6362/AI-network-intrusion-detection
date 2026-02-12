# AI Real-Time Network Intrusion Detection System using Scapy

## Project Overview

This project implements a real-time network intrusion detection system using Python, Scapy, and a machine learning model. It captures live network packets, extracts relevant features, analyzes them using an AI model, and visualizes intrusion alerts through an interactive dashboard.

The system demonstrates how cybersecurity monitoring, packet analysis, and artificial intelligence can be combined to build a practical intrusion detection solution.

---

## Key Features

### Real-Time Packet Capture

* Uses Scapy to sniff live network traffic
* Supports TCP, UDP, ICMP, and IP-based packets
* Captures packets directly from the system network interface

### AI-Based Intrusion Detection

Extracts packet features such as:

* Packet length
* Protocol number
* Source port
* Destination port

Uses a trained machine learning model to classify traffic as:

* Normal
* Intrusion

### Live Dashboard Visualization

* Built using Streamlit
* Displays:

  * Total packets analyzed
  * Intrusion count
  * Normal traffic count
  * Recent alerts table
  * Traffic distribution charts

### Automated Logging

* All predictions stored in CSV logs
* Logs include timestamp, source IP, destination IP, and prediction
* Dashboard updates automatically from logs

---

## Project Structure

```
Scapy_Project/
│
├── models/
│   └── trained_model.pkl
│
├── reports/
│   └── logs/
│       └── live_alerts.csv
│
├── src/
│   ├── sniffing/
│   │   └── packet_sniffer.py
│   └── detection/
│       └── ml_detection.py
│
├── dashboard.py
├── run.py
├── requirements.txt
└── README.md
```

---

## Installation

Install required packages:

```
pip install -r requirements.txt
```

Windows users must also install:

Npcap (required for packet sniffing)
https://npcap.com/

Install with WinPcap compatibility enabled.

---

## How to Run the Project

### Step 1: Start Packet Sniffing (Administrator Required)

Open Command Prompt as Administrator:

```
python run.py
```

This will:

* Capture live packets using Scapy
* Extract features
* Run AI predictions
* Log results

---

### Step 2: Launch Dashboard

In another terminal:

```
python -m streamlit run dashboard.py
```

The dashboard will open in a browser and update automatically.

---

## Generating Network Traffic for Testing

You can generate traffic by:

* Browsing websites
* Streaming content
* Running ping commands:

```
ping google.com
```

This will produce live packets for analysis.

---

## Ethical Usage Notice

This project is intended for:

* Educational purposes
* Authorized cybersecurity research
* Controlled network environments

Do not capture traffic on networks without permission.

---

## Technologies Used

* Python
* Scapy (packet sniffing)
* Scikit-learn (machine learning)
* Pandas and NumPy (data processing)
* Streamlit (dashboard visualization)

---

## Future Improvements

* Advanced intrusion detection models
* Real-time alert notifications
* Protocol-specific anomaly detection
* Dashboard enhancements and reporting
* Automated attack simulation testing

---

## Author Note

This project demonstrates the integration of networking fundamentals, cybersecurity monitoring, machine learning, and visualization techniques in a practical real-time system.

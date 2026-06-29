# Prodigy InfoTech Cybersecurity Internship - Task 5

# 🌐 Network Packet Analyzer

A Python-based network packet analyzer that captures and analyzes network traffic in real time. The application uses the **Scapy** library to sniff packets and display important information such as source IP address, destination IP address, protocol type, and packet payload.

This project was developed as part of the **Prodigy Infotech Cyber Security Internship (Task 05)**.

---

## 🚀 Features

* Capture live network packets
* Display source IP address
* Display destination IP address
* Identify TCP, UDP, and other IP protocols
* Display packet payload (when available)
* Lightweight command-line interface
* Real-time packet monitoring

---

## 🛠️ Technologies Used

* Python 3
* Scapy Library

---

## 📂 Project Structure

```text
PRODIGY_CS_05/
│
├── sniffer.py
└── README.md
```

---

## ⚙️ How It Works

The application continuously listens for network traffic using the **Scapy** library.

For every captured packet, it displays:

* Source IP Address
* Destination IP Address
* Protocol (TCP / UDP / Other)
* Payload Data (when available)

The program continues monitoring network traffic until the user presses **Ctrl + C** to stop it.

---

## 📦 Installation

### Clone the Repository

```bash
git clone https://github.com/anamikachauhan07/PRODIGY_CS_05.git
cd PRODIGY_CS_05
```

### Install Dependencies

```bash
pip install scapy
```

---

## ▶️ Usage

Run the program:

```bash
python sniffer.py
```

You may need to run the terminal with administrator privileges to capture network packets.

---

## 🧪 Example Output

```text
=========================================
   🌐 NETWORK PACKET ANALYZER (TASK 5)
=========================================
Status: Sniffing network packets (L3)...

[+] New Packet: 192.168.1.10 -> 142.250.183.46 | Protocol: TCP
Payload: b'GET / HTTP/1.1'
```

Press **Ctrl + C** to stop packet capture.

---

## 📊 Packet Information Displayed

| Field          | Description                                  |
| -------------- | -------------------------------------------- |
| Source IP      | Sender's IP Address                          |
| Destination IP | Receiver's IP Address                        |
| Protocol       | TCP, UDP, or Other                           |
| Payload        | First 50 bytes of packet data (if available) |

---

## 🎯 Learning Objectives

This project demonstrates:

* Network Packet Sniffing
* Packet Analysis using Scapy
* IP Address Inspection
* Protocol Identification
* Python Networking
* Cyber Security Fundamentals
* Real-Time Traffic Monitoring

---

## 👩‍💻 Author

**Anamika Chauhan**

Cyber Security Intern – Prodigy Infotech

GitHub: https://github.com/anamikachauhan07

---

## 📜 License

This project is developed for educational and learning purposes as part of the **Prodigy Infotech Cyber Security Internship (Task 05)**.


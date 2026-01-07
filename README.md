Industrial Safety AIoT System (工安自動化辨識與門禁系統)

![Status](https://img.shields.io/badge/Status-Prototype-green)
![Python](https://img.shields.io/badge/Python-3.8%20%7C%203.11-blue)
![Platform](https://img.shields.io/badge/Hardware-ESP32%20%7C%20Mirobot-lightgrey)
![AI](https://img.shields.io/badge/AI-YOLOv8-orange)

## 📖 Overview

This project is an **End-to-End AIoT solution** designed to enhance industrial safety compliance. It seamlessly integrates **Edge AI (Computer Vision)**, **Robotic Automation**, and **IoT Access Control** to detect safety gear (Hardhats/Safety Vests) and control physical access in real-time.

The system acts as an automated gatekeeper:
1.  **Detects**: Uses YOLOv8 to verify if personnel are wearing required PPE.
2.  **Decides**: Logic determines access rights based on AI confidence scores (>0.8).
3.  **Acts**: Controls a **6-axis Wlkata Mirobot** to physically grant/deny access (stamping/lifting gate) and logs data to the cloud.

## 🎥 Live Demo
**[Click here to watch the System Demo on YouTube](你的YouTube影片連結)**

## 🏗 System Architecture

The system operates on a distributed architecture to handle mixed-criticality tasks:

### 1. Perception Layer (AI Vision)
* **Model**: Custom trained **YOLOv8** model.
* **Function**: Real-time inference to detect `Hardhat`, `Safety Vest`, `No-Hardhat`, and `No-Vest`.
* **Environment**: Python 3.11 (Required for Ultralytics).

### 2. Action Layer (Robotics)
* **Hardware**: **Wlkata Mirobot** (6-DOF Robotic Arm).
* **Control**: Python SDK via Serial. Performs Pick-and-Place operations for visual feedback (O/X Signs).
* **Environment**: Python 3.8 (Constraint by legacy Robot SDK).

### 3. Edge Control Layer (IoT)
* **Controller**: **ESP32 DevKit V1**.
* **Peripherals**: RFID-RC522 (SPI), LCD1602 (I2C), Servo Motor (PWM), RGB LEDs.
* **Connectivity**: Wi-Fi + HTTP Client.
* **Cloud Integration**: Sends entry logs (UID, Timestamp, Name) to **Google Sheets** via RESTful API (Google Apps Script).

---

## 🛠 Key Technical Features

### 🔄 Multi-Environment Orchestration
To resolve the **dependency conflict** between YOLOv8 (requires Python 3.10+) and the Wlkata Robot SDK (requires Python 3.8), this project implements a **Process Isolation Strategy**.
* A `main_launcher.py` script uses `subprocess` to launch and manage two separate virtual environments simultaneously, ensuring AI performance does not compromise hardware stability.

### ☁️ Serverless IoT Logging
* Implemented a lightweight C++ `HTTPClient` on ESP32.
* Directly communicates with Google Apps Script (GAS) to log data without needing a dedicated backend server.

---

## 📂 Project Structure

```text
Industrial-Safety-AIoT/
├── firmware/                 # ESP32 Firmware (C++/Arduino)
│   └── access_control/       # Main entry point for MCU
├── src/                      # Python Source Code
│   ├── vision_yolo.py        # YOLOv8 Inference & Logic
│   ├── robot_control.py      # Robotic Arm Kinematics Control
│   └── utils/                # Utility scripts
├── models/                   # Custom trained .pt model files
├── main_launcher.py          # System Orchestrator (Subprocess Manager)
├── requirements.txt          # Python dependencies
└── README.md                 # Documentation

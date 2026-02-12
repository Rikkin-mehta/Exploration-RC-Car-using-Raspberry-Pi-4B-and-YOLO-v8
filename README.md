🚗 Exploration RC Car using Raspberry Pi 4B & YOLOv8

Edge AI · Robotics Perception · Embedded Systems · Autonomous Navigation

An autonomous exploration robot built on a Raspberry Pi 4B platform that performs real-time object detection and navigation using a custom-trained YOLOv8 model optimized for edge deployment.

This project combines robotics, computer vision, embedded systems, and control logic to demonstrate a complete perception-to-action pipeline on resource-constrained hardware.

📸 Project Showcase

<img width="303" height="303" alt="image" src="https://github.com/user-attachments/assets/a72ec54d-a3a4-40a4-9016-065563e05335" />

<img width="265" height="195" alt="image" src="https://github.com/user-attachments/assets/8712b916-0d8a-489d-8017-c9cbcd713df7" />


🎥 Demo video: - 
https://drive.google.com/file/d/1Mm6RKAMuptTnhFexVghyqa3ssaFfOqH0/view?resourcekey
https://drive.google.com/file/d/1yCE8pMCkc_NstvWONYBB6Ce2FcYlVQ9P/view?resourcekey


📌 Table of Contents

Project Motivation

System Overview

Architecture

Hardware Design

Software Pipeline

Deep Learning Model

Model Optimization for Edge

Control & Navigation Logic

Performance Metrics

Challenges & Engineering Tradeoffs

Future Enhancements

Installation Guide

Repository Structure

Learning Outcomes

1️⃣ Project Motivation

Autonomous exploration robots require:

Real-time perception

Efficient computation on limited hardware

Reliable motor control

Robust operation under variable conditions

This project demonstrates how AI perception can be deployed on edge hardware like Raspberry Pi while maintaining real-time performance — a critical skill in robotics, autonomous systems, and embedded AI.

2️⃣ System Overview

The robot performs:

✔ Object detection in real time
✔ Obstacle-aware navigation
✔ Edge AI inference
✔ Integrated perception + control loop


3️⃣ System Architecture
Camera → Frame Capture → YOLOv8 Inference
                                  →
                            Object Detection
                                  →
                           Path Planning Logic
                                   →
                             Motor Controller
                                  →
                                DC Motors

4️⃣ Hardware Design
Component	Purpose
Raspberry Pi 4B	 - Edge AI processing
; Webcam -	Vision input
; L298N Motor Driver	- Motor actuation
; 4WD RC Chassis	- Mobility platform
; 7.4V -  Li-ion Battery	Power source
; Voltage Regulator -	Stable power delivery

Key Engineering Focus:

Power distribution reliability

Thermal management

EMI noise reduction from motors


5️⃣ Software Pipeline

Capture video frame

Preprocess frame

Run YOLOv8 inference

Extract bounding boxes

Determine obstacle location

Compute navigation action

Send PWM control signals


6️⃣ Deep Learning Model

YOLOv8 custom-trained model

Trained on obstacle-focused dataset

Optimized for edge inference

Detection Targets:

Obstacles

Objects in path

Environmental elements


7️⃣ Model Optimization for Edge Deployment

To achieve real-time performance:

Reduced input resolution

Model pruning

Confidence threshold tuning

Converted PyTorch → TensorFlow Lite

Optimized frame capture pipeline

These techniques enabled 10–13 FPS performance on Raspberry Pi.


8️⃣ Control & Navigation Logic

Reactive obstacle avoidance algorithm:

If object_center_x < frame_mid:
    Turn Right
Else if object_center_x > frame_mid:
    Turn Left
Else:
    Stop / Slow Down


Motor control implemented using PWM-based speed adjustment.

9️⃣ Performance Metrics
Metric	Result
FPS	10–13
Detection Accuracy	~92%
Latency	70–90 ms
Platform	Raspberry Pi 4B

🔧 Engineering Challenges & Tradeoffs
Challenge	Solution
High inference latency	Reduced model size
Frame drops	Threaded capture pipeline
Power instability	Voltage regulator
Lighting variation	Data augmentation


🔮 Future Enhancements

SLAM integration (ORB-SLAM2 / RTAB-Map)

Sensor fusion (Camera + LiDAR)

MPC-based trajectory control

ROS2 modular architecture

Quantized INT8 model deployment

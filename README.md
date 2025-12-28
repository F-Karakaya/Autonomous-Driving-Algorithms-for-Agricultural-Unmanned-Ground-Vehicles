# 🚜 Autonomous Driving Algorithms for Agricultural Unmanned Ground Vehicles
### Tarımsal İnsansız Kara Araçları için Otonom Sürüş Algoritmaları

---

## 📌 Overview

This repository presents a **vision- and LiDAR-based autonomous driving framework** developed for **agricultural unmanned ground vehicles (UGVs)**.  
The system focuses on **autonomous lane following, obstacle avoidance, and safe navigation** in structured agricultural environments such as crop fields.

The proposed approach combines:

- **Camera-based lane (crop row) detection**
- **LiDAR-based obstacle detection and avoidance**
- **ROS-based modular software architecture**
- **Simulation-driven development and validation (Gazebo & RViz)**

The project was developed and tested in the context of **autonomous agricultural robotics competitions and research-oriented simulation studies**.

---

## 🎯 Problem Definition

In modern precision agriculture, autonomous ground vehicles are expected to:

- Navigate between crop rows without damaging plants  
- Detect and avoid static or dynamic obstacles  
- Follow predefined or visually inferred paths  
- Operate reliably under varying lighting and environmental conditions  

The challenge addressed in this work is to design a **robust autonomous driving pipeline** that enables an agricultural UGV to:

1. **Follow crop rows (green/yellow lines)**  
2. **Avoid restricted areas (red zones)**  
3. **Safely bypass obstacles using LiDAR perception**  
4. **Complete the route fully autonomously**

---

## 🧠 System Architecture

The autonomous driving system follows a **sensor-fusion-based reactive navigation architecture**:

- **RGB Camera**  
  Used for lane / crop row detection via color segmentation and centroid tracking.

- **LiDAR Sensor**  
  Used for obstacle detection and local environment awareness.

- **IMU (Optional / Extendable)**  
  Can be integrated for state estimation and motion stability.

- **ROS (Robot Operating System)**  
  Provides modular communication, visualization, and control.

### High-Level Control Loop

```text
Camera Image ──▶ Lane Detection ──▶ Steering Command  
│  
└────▶ LiDAR Scan ──▶ Obstacle Avoidance ──▶ Velocity Adjustment  
```

---

## 🌱 Lane Following & Obstacle Avoidance Scenarios

### 🟢 Green Lane Following with Obstacle Avoidance

In this scenario, the vehicle follows a **green crop row**, avoids **restricted red regions**, and dynamically reacts to obstacles detected by LiDAR.

- Green line: navigable crop row  
- Red areas: forbidden regions  
- Obstacles: bypassed safely without stopping the mission  

![Green Lane & Obstacle Avoidance](images/scene-obstacle-avoidance.png)

---

### 🟡 Yellow Lane Following with Obstacle Avoidance

In this scenario, the UGV follows a **yellow lane** representing crop alignment or guidance markers while simultaneously avoiding obstacles.

This setup is particularly useful for:
- Early-stage crops  
- Artificial lane markings  
- Simulation-based benchmarking  

![Yellow Lane Following](images/scene-yellow-line.jpg)

---

## 🧪 Simulation Environment

Simulation plays a critical role in validating autonomous driving algorithms before real-world deployment.

The system was tested using:

- **Gazebo** for realistic physics-based simulation  
- **RViz** for sensor visualization (camera, LiDAR, cost perception)  
- **SolidWorks-based robot model** imported into ROS  

Simulation environments include:
- Crop rows  
- Weeds  
- Static obstacles  
- Narrow passages  

Different **camera angles, vehicle speeds, and sensor placements** were tested to determine optimal configurations.

---

## 🧩 Core Algorithm: `lane_detection.py`

The main autonomous driving logic is implemented in the `lane_detection.py` ROS node.

### 🔹 Node Responsibilities

- Subscribe to camera and LiDAR topics  
- Detect crop rows using computer vision  
- Compute steering commands based on lane deviation  
- Adjust motion based on obstacle proximity  
- Publish velocity commands to the robot  

---

### 🔹 Camera-Based Lane Detection

1. Incoming RGB images are converted to **HSV color space**  
2. A **color mask** is applied to isolate green/yellow crop rows  
3. **Image moments** are used to compute the centroid of the detected lane  
4. The **horizontal deviation** from the image center is calculated  
5. Steering is adjusted proportionally to the deviation  

This approach provides:
- Fast execution  
- Low computational cost  
- Robust performance in structured agricultural scenes  

---

### 🔹 LiDAR-Based Obstacle Avoidance

LiDAR scan data is divided into angular regions:

- Front  
- Front-left  
- Front-right  

The algorithm:
- Continuously monitors obstacle distances  
- Overrides camera-based steering when an obstacle is detected  
- Executes **reactive left/right avoidance maneuvers**  
- Reduces speed during avoidance for safety  

This ensures **collision-free navigation** even when visual cues are insufficient.

---

### 🔹 Motion Control Strategy

The vehicle uses **differential drive control**:

- `linear.x` → forward speed  
- `angular.z` → steering (yaw rotation)  

Control decisions prioritize:
1. Obstacle safety  
2. Lane tracking accuracy  
3. Smooth and stable motion  

---

## ⚙️ Technologies & Tools

- **Programming Language:** Python  
- **Framework:** ROS (Robot Operating System)  
- **Computer Vision:** OpenCV  
- **Sensors:** RGB Camera, LiDAR  
- **Simulation:** Gazebo, RViz  
- **Robot Modeling:** SolidWorks  

---

## 🚀 Key Contributions

✔ Vision-based crop row tracking  
✔ LiDAR-based reactive obstacle avoidance  
✔ Sensor-fusion-driven autonomous navigation  
✔ ROS-compliant modular software design  
✔ Simulation-first development methodology  

---

## 🔬 Conclusion

This project demonstrates that **combining camera-based lane detection with LiDAR-based obstacle avoidance** enables reliable autonomous navigation for agricultural unmanned ground vehicles.

The proposed approach:
- Reduces the need for manual intervention  
- Increases operational safety  
- Provides a scalable foundation for real-world agricultural robots  

The system can be extended with:
- SLAM-based global navigation  
- GPS integration  
- Learning-based perception modules  

---

## 📬 Contact

**Furkan Karakaya**  
AI & Computer Vision Engineer  
📧 se.furkankarakaya@gmail.com  

---

⭐ If you find this project useful, consider starring the repository!

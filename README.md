# CAD/CAM Quadruped Robot

A CAD-based quadruped robot design project featuring mechanical part modelling, robot assembly, motion demonstration, and Python-based gait calculation.

## Project Overview

This project focuses on designing a simplified four-legged robot with a rectangular body and four identical legs. Each leg has two degrees of freedom (DOF):

- Hip joint
- Knee joint

The project combines mechanical CAD design with a mathematical Python gait model to demonstrate the basic movement concept of a quadruped robot.

## Tools and Technologies

- **CAD Software:** SOLIDWORKS 2023
- **Programming Language:** Python
- **Units:** MMGS (millimetre, gram, second)

## Robot Design Specifications

| Component | Dimension |
|---|---:|
| Body Length | 300 mm |
| Body Width | 180 mm |
| Body Height | 80 mm |
| Upper Leg Length | 120 mm |
| Lower Leg Length | 140 mm |
| Foot Diameter | 35 mm |

## Project Features

1. 3D CAD modelling of robot components.
2. Four-legged robot assembly.
3. Hip and knee joint arrangement.
4. Motion demonstration using SOLIDWORKS.
5. Python-based trot gait calculation.
6. Joint-angle data generation and graphical output.

## Python Gait Model

A Python program demonstrates a mathematical trot gait pattern.

- Gait type: Trot
- Duration: 2 seconds
- Frequency: 1 Hz
- Samples: 200

The program generates hip and knee joint-angle profiles and saves the calculated data as a CSV file with a corresponding graph.

## Project Files

## Project Files

- `01_CAD_Parts` – CAD component models.
- `02_CAD_Assembly` – Robot assembly files.
- `03_Simulation` – Simulation-related files, where uploaded.
- `04_Screenshots` – Project screenshots.
- `05_Python_Gait` – Python gait program and generated outputs.
- `06_Project_Report` – Complete project report and documentation files.
- `Robot_Design_Specifications.txt` – Robot dimensions and design details.

## Project Report

The project report is included in this repository and explains the design, assembly, motion demonstration, Python gait calculation, and project limitations.

## Complete Project and Simulation Files

Some large simulation files are shared separately through Google Drive.

[Open Complete Project Folder on Google Drive](https://drive.google.com/drive/folders/1knGlYOgs27ox1EjsdusqvnVr6cSn4cQX?usp=sharing)

## Project Limitations

This project demonstrates CAD modelling, assembly, visual motion, and mathematical gait calculations. It does not represent a physically manufactured robot or a dynamically validated walking robot.

## Future Scope

- Develop a physical quadruped robot prototype.
- Integrate servo motors and motor controllers.
- Implement real-time gait control.
- Add sensors and obstacle detection.
- Explore ROS 2 integration.

---

**Project Title:** CAD/CAM Quadruped Robot  
**Submitted by:** Mamta Prajapati  
**Year:** 2026

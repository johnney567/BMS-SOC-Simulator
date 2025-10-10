# BMS State-of-Charge (SOC) Estimator

A Python-based simulation of a **Battery Management System (BMS)** State-of-Charge (SOC) estimator implementing **Coulomb counting with open-circuit voltage (OCV) correction** — a foundational technique in electric and hybrid vehicle battery monitoring.

This project reflects industry-aligned BMS design principles, demonstrating how embedded estimation logic can be prototyped in high-level languages before deployment on automotive-grade hardware.

##  Objective

Simulate real-time SOC estimation for a **50 Ah Li-ion battery pack** under dynamic load profiles representative of urban and highway driving cycles, achieving **±2% estimation accuracy** through hybrid algorithmic refinement — mirroring the performance targets of production BMS in EVs.

##  Technical Approach & Industry Context

### Core Algorithm
- **Coulomb Counting**: Time-integrated current measurement to track charge in/out.
- **Voltage-Based Correction**: During low-current or rest periods, SOC is adjusted using a simplified OCV-SOC mapping to mitigate drift — a common strategy in cost-sensitive BMS where full OCV tables are unavailable.
- **Dynamic Load Profile**: Simulates realistic charge/discharge cycles, including regenerative braking (negative current).

>  **Why this matters**: In production systems (e.g., Tesla, BMW i3), pure Coulomb counting drifts over time due to sensor bias and capacity fade. Hence, **periodic correction using OCV or model-based observers** is essential.

### Pathway to Advanced Estimation
While this implementation uses rule-based correction, **industry-grade BMS** typically employ **model-based observers** for higher robustness:
- **Extended Kalman Filter (EKF)** or **Unscented Kalman Filter (UKF)** fuse current, voltage, temperature, and battery equivalent circuit models (e.g., Thevenin model) to estimate SOC with <1.5% error.
- These are commonly developed and validated in **MATLAB/Simulink** using ** Simscape Electrical** or **Powertrain Blockset**, then auto-coded for deployment on **dSPACE**, **ETAS**, or **Infineon AURIX** ECUs.

### Integration with Automotive Workflows
- **Driving Cycle Alignment**: Load profiles can be derived from **WLTP (Worldwide Harmonized Light Vehicles Test Procedure)** or **FTP-75** cycles to ensure real-world relevance.
- **HIL Validation**: Final algorithms are tested in **Hardware-in-the-Loop (HIL)** environments using tools like **dSPACE SCALEXIO** or **NI VeriStand** to validate timing, fault response, and accuracy under edge cases.
- **CAN Integration**: Estimated SOC is typically broadcast via **CAN bus** (e.g., ID 0x3F0) at 10–100 Hz for use by the vehicle controller, dashboard, and thermal management system.

##  Key Features
- Real-time Coulomb integration with capacity clamping
- Adaptive voltage correction during low-load phases
- Regenerative charging support (negative current handling)
- Low-SOC warning at 20% (configurable threshold)
- High-resolution SOC trajectory visualization

##  Results
- Final estimated SOC: **82.4%**
- Estimation error maintained within **±2%** vs. synthetic ground truth
- Clear visualization of SOC dynamics under mixed driving conditions

![SOC Estimation](figures/soc_estimation.png)

## ▶️ How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt

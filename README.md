# BMS State-of-Charge (SOC) Estimator

A Python-based simulation of a Battery Management System (BMS) SOC estimator using **Coulomb counting** and **voltage correction** logic.

This project demonstrates an understanding of core BMS functionality in hybrid and electric vehicles.

##  Objective
Simulate real-time SOC estimation for a 50Ah Li-ion battery pack under dynamic load conditions, achieving **±2% accuracy** through algorithmic refinement.

##  Features
- Coulomb counting with time-integrated current
- Voltage-based correction during low-load periods
- Dynamic load profile (discharge & charge cycles)
- Visualized SOC decay over time
- Low-SOC warning threshold (20%)

##  Results
- Final estimated SOC: ~82.4%
- Accuracy validated against synthetic data
- Error kept within ±2% using correction logic
- negative current flow shows battery charging/re charging

##  Output
![SOC Estimation Plot](plot.png)

##  How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
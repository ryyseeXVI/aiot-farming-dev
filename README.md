# AIOT Farming Dev

## Table of Contents
- [Introduction](#introduction)
- [Technologies Used](#technologies-used)
- [Project Architecture](#project-architecture)
- [Simulation with Wokwi](#simulation-with-wokwi)
- [Analysis with Edge Impulse](#analysis-with-edge-impulse)
- [CSV Data Management](#csv-data-management)
- [Configuration and Deployment](#configuration-and-deployment)
- [Contributing](#contributing)

## Introduction
This project, **AIOT Farming Dev**, aims to provide an innovative solution for precision agriculture. It integrates simulation and data analysis tools to optimize the management of a connected agricultural system.

## Technologies Used
- **Wokwi**: A simulation platform used to virtually test embedded systems and prototypes.
- **Edge Impulse**: A data analysis and machine learning platform for IoT devices.
- Python for developing scripts and processing data.
- CSV files for managing training and testing datasets intended for Edge Impulse uploads.

## Project Architecture
The project is organized as follows:

- **EI/**: Contains the main scripts, including `main.py` which generates realistic environmental data (light, humidity, temperature) for training and testing, and saves them as CSV files for machine learning.
- **Wokwi/**: Contains simulation-related files, including `diagram.json` and a `main.py` script for running the simulation.
- **docs/**: Documentation and supplementary resources.
- **README.md**: This documentation file.

## Simulation with Wokwi
The **Wokwi/** folder holds all the resources required to simulate the system:

- `diagram.json`: Configuration file for simulating circuits and embedded systems.
- `main.py`: A script that initializes and runs the simulation.

Use Wokwi to test and validate the behavior of your IoT models virtually before deployment.

## Analysis with Edge Impulse
Edge Impulse is used to analyze collected data and train machine learning models.

- The CSV files in the `EI/chunks/train/` and `EI/chunks/test/` folders contain the training and testing data.
- These files are prepared and uploaded to the Edge Impulse platform to create and fine-tune models tailored to real-world agricultural scenarios.

## CSV Data Management
The data is organized as follows:

- `train_realistic_part1.csv` to `train_realistic_part5.csv`: Training files capturing various conditions and scenarios.
- `test_realistic_part1.csv`: The testing file for validating the models.

Ensure that the data meets the Edge Impulse format requirements during upload to optimize model training.

## Configuration and Deployment
- **Local Simulation**: Use the script in the Wokwi folder to launch a simulation of your system.
- **Upload to Edge Impulse**: Follow the official Edge Impulse documentation to upload your CSV files and train your models.
- **Deployment**: Once validated, the trained model can be integrated into the embedded system for real-time decision making in the field.

## Contributing
Contributions are welcome!

1. Fork the project.
2. Create your feature branch (`git checkout -b feature/your-feature`).
3. Commit your changes (`git commit -m 'Add new feature'`).
4. Push the branch (`git push origin feature/your-feature`).
5. Open a Pull Request.

---

Developed by ryyseeXVI.
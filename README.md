# Arjuna Teaching Workspace

Minimal ROS 2 workspace for learning ROS 2, Sensor Integration, and Autonomous Navigation.

## Setup Instructions

### 1. Create the workspace

```bash
mkdir Arjuna_ws
cd Arjuna_ws
```

### 2. Clone this repository

```bash
git clone https://github.com/Parth-Harmalkar/Arjuna_ws.git .
```

### 3. Clone required drivers/packages

Move into the `src` folder:

```bash
cd src
```

Clone the LiDAR driver:

```bash
git clone https://github.com/Slamtec/sllidar_ros2.git
```

Clone the BNO055 IMU driver:

```bash
git clone https://github.com/flynneva/bno055.git
```

### 4. Install additional dependencies

Install I2C tools and Python SMBus library for the ultrasonic package:

```bash
sudo apt install python3-smbus2 i2c-tools
```

### 5. Build the workspace

Return to the workspace root:

```bash
cd ..
```

Build:

```bash
colcon build --symlink-install
```

### 6. Source the workspace

```bash
source install/setup.bash
```

## Included Packages

- `sensor_imu` → IMU integration and visualization
- `sensor_lidar` → LiDAR integration
- `sensor_ultrasonic` → Ultrasonic sensor integration using I2C and ROS Range messages
- `ros2_basics` → ROS 2 learning examples
- `sllidar_ros2` → Slamtec LiDAR driver
- `bno055` → BNO055 IMU driver

````bash


```text
````

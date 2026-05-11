# Arjuna Teaching workspace

Minimal ROS 2 workspace for learning ROS2 , Sensor Integration and Autonomous Navigation.

## Setup Instructions

1. Create a workspace : `mkdir Arjuna_ws`
2. `cd Arjuna_ws`
3. Clone this repo: `git clone https://github.com/Parth-Harmalkar/Arjuna_ws`
4. Clone the driver (ignored by git):
   ```bash
   cd src
   git clone [https://github.com/Slamtec/sllidar_ros2.git](https://github.com/Slamtec/sllidar_ros2.git)
   ```
5. Build the workspace (current directory should be Arjuna_ws):

```bash
 colcon build --symlink-install
 source install/setup.bash


```

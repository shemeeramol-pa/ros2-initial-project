# ROS2 Initial Project

## Overview

This project demonstrates communication between multiple ROS 2 nodes using publishers-subscribers, and a launch file. It simulates a simple robotic system where a LiDAR sensor detects obstacles, the wheels decide whether the robot should move or stop, and the robotic arm responds according to the robot's state.

## Project Structure

```
src/
├── lidar/
│   └── scripts/
│       └── lidar.py
├── wheels/
│   └── scripts/
│       └── wheels.py
└── arms/
    ├── scripts/
    │   └── arms.py
    └── launch/
        └── robot.launch.py
```

## Node Communication

### LiDAR Node (`lidar.py`)

* Publishes `sensor_msgs/LaserScan` messages on the `/scan` topic.
* Simulates obstacle distances by publishing values from 0 to 10 repeatedly.

### Wheels Node (`wheels.py`)

* Subscribes to the `/scan` topic.
* Reads the LiDAR distance.
* Publishes the robot state on the `/state` topic.

  * Distance **0–3** → `STOP`
  * Distance **greater than 3** → `MOVE`

### Arms Node (`arms.py`)

* Subscribes to the `/state` topic.
* Keeps the arm **static** while the robot is moving.
* Moves the arm when the robot is stopped.

## Topic Flow
```
LiDAR Node
    |
    |  /scan (LaserScan)
    v
Wheels Node
    |
    |  /state (String)
    v
Arms Node
```

## Build

```bash
cd ~/intern_ws
colcon build
source install/setup.bash
```

## Run

Launch all nodes together:

```bash
ros2 launch arms robot.launch.py
```

## Technologies Used

* ROS 2 Humble
* Python
* Publisher–Subscriber Communication
* Launch Files
* Ubuntu Linux

## Author

**Shemeera**

GitHub: https://github.com/shemeeramol-pa

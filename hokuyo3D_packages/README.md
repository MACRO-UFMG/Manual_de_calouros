# hokuyo_3dscan
This is a ROS package for operation of the Hokuyo 30LX in a 3D Scan.

In this package is considered that the Hokuyo is coupled to a servor motor Dynamixel.

The codes send commands to the Dynamixel using a serial port, which make the axis spinning 360 degrees changing the spin side in each cycle.

With the Hokuyo spinning, transformations are applied to the scan data, generating a point cloud 3D.

This package can be used in real experimentes or in the CoppeliaSim.

## Installation

### Dependencies

```
$ sudo apt-get install ros-kinetic-urg-node ros-kinetic-tf2-sensor-msgs -y
```

#### Optional for Catkin Build
```
$ sudo sh -c 'echo "deb http://packages.ros.org/ros/ubuntu `lsb_release -sc` main" > /etc/apt/sources.list.d/ros-latest.list'
$ wget http://packages.ros.org/ros.key -O - | sudo apt-key add -
$ sudo apt-get update
$ sudo apt-get install python-catkin-tools
```

### Building Package


Install this package on your catking workspace:

```
$ cd ~/catkin_ws/src/
$ git clone https://github.com/ITVRoC/hokuyo_3dscan.git
$ cd ..
$ catkin build
```

## Tutorial

### Hokuyo 30LX plus Dynamixel

1. Change the param value of `ip_address` in `urg_node` at `launch/Hokuyo3D.launch` for the Hokuyo Ip addres in your computer.

2. Set the serial port name where the dynamixel is connect buy changing the param value of `port` in `hokuyo_node`.

3. Be sure that the serial port is open for communication. Type in terminal the following:

```
$ sudo chmod 777 /dev/PORT_NAME
```

4. Run:

```
$ roslaunch hokuyo_3dscan Hokuyo3D.launch
```

### CoppeliaSim

This is a simple code for transformation of the simulated hokuyo scan to the 3D frame.

1. Start the simulation using the model of hokuyo with motor in CoppeliaSim

2. Run:

```
$ roslaunch hokuyo_3dscan CoppeliaSim.launch
```

#!/usr/bin/env python3

import os
import sys

import rclpy

from rclpy.node import Node
from geometry_msgs.msg import Twist

sys.path.append(os.path.dirname(__file__))

from STservo_sdk import PortHandler, sts


class CmdVelMotorController(Node):
    
    def __init__(self):
        super().__init__("cmd_vel_motor_controller")
        
        # Parameters for Motor controller
        self.port = "/dev/ttyUSB2"
        self.baudrate = 1000000
        self.wheel_sep = 0.30
        self.motor_acc = 0
        
        self.speed_scaling = 3000
        
        # Serial Driver
        self.portHandler = PortHandler(self.port)
        self.packetHandler = sts(self.portHandler)
        
        self.initialize_motors()
        
        # cmd_vel subscriber
        self.cmd_vel_subscriber = self.create_subscription(
            Twist,
            "/cmd_vel",
            self.cmd_vel_callback,
            10
        )
        
        self.get_logger().info("CmdVel Motor Controller Ready.")
        
    def initialize_motors(self):
        
        if not self.portHandler.openPort():
            raise RuntimeError(f"Failed to open port: {self.port}")

        if not self.portHandler.setBaudRate():
            raise RuntimeError(f"Failed to set baudrate: {self.baudrate}")
        
        # Enable wheel mode
        for motor_id in [1, 2, 3, 4]:
            self.packetHandler.WheelMode(motor_id)
            
            self.packetHandler.write1ByteTxRx(
                motor_id,
                40,
                1
            )
            
            self.get_logger().info("Motors Initialized.")
    
    def cmd_vel_callback(self, msg):
        
        linear_vel = msg.linear.x
        angular_vel = msg.angular.z
        
        # Differential Drive Kinematics
        right_velocity = (
            (linear_vel) + ((angular_vel * self.wheel_sep) / 2.0)
        )
        
        left_velocity = (
            (linear_vel) - ((angular_vel * self.wheel_sep) / 2.0)
        )
        
        # Convert to STS3215 units
        right_speed = int(
            right_velocity * self.speed_scaling
        )
        
        left_speed = int(
            left_velocity * self.speed_scaling
        )
        
        self.send_motor_command(left_speed, right_speed)
        
    def send_motor_command(self, left_speed, right_speed):
        try:
            # Left side mirrored
            left_value = self.packetHandler.sts_toscs(
                -left_speed,
                15
            )
            
            left_packet = [
                self.motor_acc,
                0, 0, 0, 0,
                self.packetHandler.sts_lobyte(
                    left_value
                )
            ]
            
            # Right side
            right_value = self.packetHandler.sts_toscs(
                right_speed,
                15
            )
            
            right_packet = [
                self.motor_acc,
                0, 0, 0, 0,
                self.packetHandler.sts_lobyte(
                    right_value
                )
            ]
            
            self.packetHandler.groupSyncWrite.clearParam()
            
            # Left Motors
            self.packetHandler.groupSyncWrite.addParam(
                1,
                left_packet
            )
            
            self.packetHandler.groupSyncWrite.addParam(
                4,
                left_packet
            )
            
            # Right Motors
            self.packetHandler.groupSyncWrite.addParam(
                2,
                right_packet
            )
            
            self.packetHandler.groupSyncWrite.addParam(
                3,
                right_packet
            )
            
            self.packetHandler.groupSyncWrite.txPacket()
            
        except Exception as e:
            self.get_logger.error(
                f"Motor Error : {e}"
            )
            
    def stop_motors(self):
        try:
            self.packetHandler.WriteSpec(
                254,
                0,
                self.motor_acc
            )
        except Exception:
            pass
        
def main(args=None):

    rclpy.init(args=args)

    node = CmdVelMotorController()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:

        node.portHandler.closePort()

        node.destroy_node()

        rclpy.shutdown()


if __name__ == '__main__':
    main()
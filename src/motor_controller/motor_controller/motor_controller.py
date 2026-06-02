#!/usr/bin/env python3

import os
import sys

import rclpy
from rclpy.node import Node

sys.path.append(os.path.dirname(__file__))

from STservo_sdk import PortHandler, sts


class MotorController(Node):
    
    def __init__(self):
        super().__init__("motor_controller")
        
        self.port = "/dev/ttyUSB2"
        self.baud_rate = 1000000
        
        self.portHandler = PortHandler(
            self.port
        )
        
        self.packetHandler = sts(
            self.portHandler
        )
        
        self.initialize_motors()
        
    def initialize_motors(self):
        
        # Port Handle initialization
        if self.portHandler.openPort():
            self.get_logger().info(
                f"Opened {self.port}"
            )
            
        else:
            raise RuntimeError(
                f"Cannot Open {self.port}"
            )
        
        # Baudrate Initialization
        if self.portHandler.setBaudRate(
            self.baud_rate
        ):
            self.get_logger().info(
                f"Set Baudrate {self.baud_rate}"
            )
        
        else:
            raise RuntimeError(
                f"Cannot set Baudrate {self.baud_rate}"
            )
            
        for motor_id in [1, 2, 3, 4]:
            self.packetHandler.WheelMode(
                motor_id
            )
            
            self.packetHandler.write1ByteTxRx(
                motor_id,
                40,
                1
            )
        
        self.get_logger().info(
            "Motors ready."
        )
        
        
def main(args=None):

    rclpy.init(args=args)

    node = MotorController()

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
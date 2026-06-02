#!/usr/bin/env python3

import os
import sys

import rclpy

from rclpy.node import Node
from std_msgs.msg import Int64

sys.path.append(os.path.dirname(__file__))

from STservo_sdk import (
    PortHandler,
    sts,
    GroupSyncRead,
    COMM_SUCCESS
)


class EncoderReader(Node):
    
    def __init__(self):
        
        super().__init__("encoder_reader")
        
        self.port = "/dev/ttyUSB2"
        self.baudrate = 1000000
        
        self.left_ticks_pub = self.create_publisher(
            Int64,
            "/left_ticks",
            10
        )
        
        self.right_ticks_pub = self.create_publisher(
            Int64,
            "/right_ticks",
            10
        )
        
        self.total_left_ticks = 0
        self.total_right_ticks = 0
        
        self.prev_left_ticks = 0
        self.prev_right_ticks = 0
        
        self.portHandler = PortHandler(self.port)
        self.packetHandler = sts(self.portHandler)
        
        self.initialize_encoder()
        
        self.timer = self.create_timer(0.05, self.update_ticks)
        
        
    def initialize_encoder(self):
        
        if not self.portHandler.openPort():
            raise RuntimeError(
                f"Failed to open port {self.port}"
            )
            
        if not self.portHandler.setBaudRate(self.baudrate):
            raise RuntimeError(
                f"Failed to set baudrate {self.baudrate}"
            )
            
        self.groupSyncRead = GroupSyncRead(
            self.packetHandler,
            56,
            4
        )
        
        self.groupSyncRead.addParam(1)
        self.groupSyncRead.addParam(2)
        
        self.get_logger().info(
            "Encoder Reader Ready."
        )
            
    
    def update_ticks(self):
        
        result = self.groupSyncRead.txRxPacket()
        
        if result != COMM_SUCCESS:
            return
        
        # Right Encoder
        pos_r = self.groupSyncRead.getData(
            2,
            56,
            2
        )
        
        if pos_r is not None:
            raw_r = int(pos_r / 2.5)
            
            if self.prev_right_ticks != 0:
                diff = raw_r - self.prev_right_ticks
                
                if diff > 16000:
                    diff -= 32768
                elif diff < 16000:
                    diff += 32768
                    
                self.total_right_ticks += diff
                
            self.prev_right_ticks = raw_r
            
        # Left Encoder
        pos_l = self.groupSyncRead.getData(
            1,
            56,
            2
        )
        
        if pos_l is not None:
            raw_l = int(pos_l / 2.5)
            
            if self.prev_left_ticks != 0:
                diff = raw_l - self.prev_left_ticks
                
                if diff > 16000:
                    diff -= 32768
                elif diff < 16000:
                    diff += 32768
                    
                # Mirror mounted wheel
                self.total_left_ticks -= diff
                
            self.prev_left_ticks = raw_l
            
        left_msg = Int64()
        left_msg.data = self.total_left_ticks
        
        right_msg = Int64()
        right_msg.data = self.total_right_ticks
        
        self.left_ticks_pub.publish(left_msg)
        self.right_ticks_pub.publish(right_msg)
        
        
    def destroy_node(self):
        self.portHandler.closePort()
        super().destroy_node()
        
        
def main(args=None):
    rclpy.init(args=args)
    
    node = EncoderReader()
    
    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:

        node.destroy_node()

        rclpy.shutdown()


if __name__ == '__main__':
    main()
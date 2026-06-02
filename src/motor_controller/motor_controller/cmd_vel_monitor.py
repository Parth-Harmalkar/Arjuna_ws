#!/usr/bin/env python3

import rclpy
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class CmdVelMonitor(Node):
    
    def __init__(self):
        super().__init__("cmd_vel_monitor")
        
        self.create_subscription(
            Twist,
            "/cmd_vel",
            self.cmd_vel_callback,
            10
        )
        
        self.get_logger().info(
            "CmdVel Monitor started."
        )
        
        
    def cmd_vel_callback(self, msg):
        self.get_logger().info(
            f"\n"
            f"Linear X : {msg.linear.x:.2f}\n"
            f"Angular Z : {msg.angular.z:.2f}\n"
        )
        

def main(args=None):
    rclpy.init(args=args)
    node = CmdVelMonitor()
    
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
        
        
if __name__ == "__main__":
    main()

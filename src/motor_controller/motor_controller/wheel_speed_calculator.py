#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class WheelSpeedCalculator(Node):
    
    def __init__(self):
        super().__init__("wheel_speed_calculator")
        self.wheel_separation = 0.30
        
        self.cmd_vel_subscription = self.create_subscription(
            Twist,
            "/cmd_vel",
            self.cmd_vel_callback,
            10
        )
        
        self.get_logger().info("Wheel speed calculator started.")
        
    def cmd_vel_callback(self, msg):
        linear_vel = msg.linear.x
        angular_vel = msg.angular.z
        
        right_velocity = (
            (linear_vel) + ((angular_vel * self.wheel_separation) / 2.0)
        )
        
        left_velocity = (
            (linear_vel) - ((angular_vel * self.wheel_separation) / 2.0)
        )
        
        self.get_logger().info(
            f"\n"
            f"Linear Velocity : {linear_vel:.2f}\n"
            f"Angular Velocity: {angular_vel:.2f}\n"
            f"Left Wheel      : {left_velocity:.2f}\n"
            f"Right Wheel     : {right_velocity:.2f}"
        )
        
def main(args=None):
    rclpy.init(args=args)
    
    node = WheelSpeedCalculator()
    
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
        

if __name__ == "__main__":
    main()

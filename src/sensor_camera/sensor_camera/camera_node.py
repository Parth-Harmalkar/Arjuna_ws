#!/usr/bin/env python3

import rclpy
import depthai as dai

from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge


class CameraNode(Node):
    def __init__(self):
        super().__init__("camera_node")

        self.bridge = CvBridge()

        self.pub_image = self.create_publisher(Image, "/camera/image_raw", 10)

        # DepthAI Pipeline
        self.pipeline = dai.Pipeline()

        cam_rgb = self.pipeline.create(dai.node.ColorCamera)

        cam_rgb.setPreviewSize(640, 360)
        cam_rgb.setInterleaved(False)
        cam_rgb.setFps(30)

        xout_rgb = self.pipeline.create(dai.node.XLinkOut)
        xout_rgb.setStreamName("rgb")

        cam_rgb.preview.link(xout_rgb.input)

        self.device = dai.Device(self.pipeline)

        self.rgb_queue = self.device.getOutputQueue(
            name="rgb", maxSize=4, blocking=False
        )

        self.timer = self.create_timer(0.03, self.publish_frame)

        self.get_logger().info("OAK-D lite Camera Started.")

    def publish_frame(self):
        in_rgb = self.rgb_queue.tryGet()

        if in_rgb is None:
            return

        frame = in_rgb.getCvFrame()

        msg = self.bridge.cv2_to_imgmsg(frame, encoding="bgr8")

        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = "camera_optical_frame"

        self.pub_img.publish(msg)


def main(args=None):

    rclpy.init(args=args)

    node = CameraNode()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.device.close()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()

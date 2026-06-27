#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from sensor_msgs.msg import LaserScan
from std_msgs.msg import String


class Wheels(Node):

    def __init__(self):
        super().__init__('wheels')

        # Subscribe to LiDAR topic
        self.lidar_subscriber = self.create_subscription(
            LaserScan,
            '/scan',
            self.lidar_callback,
            10
        )

        # Publish robot state
        self.state_publisher = self.create_publisher(
            String,
            '/state',
            10
        )

        self.get_logger().info("Wheels node started.")

    def lidar_callback(self, msg):

        # Check if LiDAR data exists
        if len(msg.ranges) == 0:
            self.get_logger().warn("No LiDAR data received.")
            return

        distance = msg.ranges[0]

        state_msg = String()

        # Decide robot state
        if 0 <= distance <= 3:
            state_msg.data = "STOP"
        else:
            state_msg.data = "MOVE"

        # Publish state
        self.state_publisher.publish(state_msg)

        self.get_logger().info(
            f"Distance: {distance:.2f} m | Published State: {state_msg.data}"
        )


def main(args=None):
    rclpy.init(args=args)

    node = Wheels()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

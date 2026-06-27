#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from std_msgs.msg import String


class Arms(Node):

    def __init__(self):
        super().__init__('arms')

        # Subscribe to robot state
        self.subscription = self.create_subscription(
            String,
            '/state',
            self.state_callback,
            10
        )

        # Timer to control arm movement
        self.timer = self.create_timer(0.5, self.arm_motion)

        self.robot_state = "MOVE"

        self.get_logger().info("Arms node started.")

    def state_callback(self, msg):
        self.robot_state = msg.data
        self.get_logger().info(f"Robot State: {self.robot_state}")

    def arm_motion(self):

        if self.robot_state == "STOP":
            # Robot is stopped -> move arm
            self.get_logger().info("Arm Moving...")
        else:
            # Robot is moving -> keep arm still
            self.get_logger().info("Arm Static")


def main(args=None):
    rclpy.init(args=args)

    node = Arms()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

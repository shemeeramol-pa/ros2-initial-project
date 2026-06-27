#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan

class FakeLidarPublisher(Node):
    def __init__(self):
        super().__init__('fake_lidar_publisher')

        self.publisher_ = self.create_publisher(
            LaserScan,
            '/scan',
            10
        )

        self.timer = self.create_timer(1.0, self.publish_scan)  # 1 second
        self.value = 0

    def publish_scan(self):
        msg = LaserScan()

        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'laser_frame'

        msg.angle_min = 0.0
        msg.angle_max = 0.0
        msg.angle_increment = 0.0

        msg.range_min = 0.0
        msg.range_max = 10.0

        # Publish current value as a single range reading
        msg.ranges = [float(self.value)]

        self.publisher_.publish(msg)

        self.get_logger().info(f'Published scan: {self.value}')

        self.value += 1
        if self.value > 10:
            self.value = 0



def main(args=None):
    rclpy.init(args=args)

    node = FakeLidarPublisher()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

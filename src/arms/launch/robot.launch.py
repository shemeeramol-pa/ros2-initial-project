from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([

        Node(
            package='lidar',
            executable='lidar.py',
            name='lidar'
        ),

        Node(
            package='wheels',
            executable='wheels.py',
            name='wheels'
        ),

        Node(
            package='arms',
            executable='arms.py',
            name='arms'
        ),

    ])

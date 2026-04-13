import launch
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.substitutions import FindPackageShare
import os

def generate_launch_description():

    # =========================
    # TF 坐标树
    # =========================
    tf_node = Node(
        package='laser_sim',
        executable='tf_complete',
        name='tf_complete',
        output='screen'
    )

    # =========================
    # LaserScan 仿真
    # =========================
    laser_node = Node(
        package='laser_sim',
        executable='laser_sim',
        name='laser_sim',
        output='screen'
    )

    # =========================
    # SLAM Toolbox（官方 launch）
    # =========================
    slam_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                FindPackageShare('slam_toolbox').find('slam_toolbox'),
                'launch',
                'online_async_launch.py'
            )
        ),
        launch_arguments={
            'base_frame': 'base_link',
            'map_frame': 'map',
            'odom_frame': 'odom',
            'max_laser_range': '10.0',
            'transform_timeout': '0.5'
        }.items()
    )

    return LaunchDescription([
        tf_node,
        laser_node,
        slam_launch
    ])
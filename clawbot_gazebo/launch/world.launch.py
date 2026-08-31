"""
Launch file principal : démarre Gazebo Harmonic avec le monde
clawbot_world.sdf (sol + 3 cubes colorés + 3 cibles), publie la
description du robot, et spawn le Clawbot dans la simulation.

Usage:
    ros2 launch clawbot_gazebo world.launch.py
"""

import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    pkg_gazebo = get_package_share_directory("clawbot_gazebo")
    pkg_description = get_package_share_directory("clawbot_description")
    pkg_ros_gz_sim = get_package_share_directory("ros_gz_sim")

    world_file = os.path.join(pkg_gazebo, "worlds", "clawbot_world.sdf")
    xacro_file = os.path.join(pkg_description, "urdf", "clawbot.gazebo.xacro")

    # Démarre Gazebo Harmonic avec notre monde
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_ros_gz_sim, "launch", "gz_sim.launch.py")
        ),
        launch_arguments={"gz_args": f"-r {world_file}"}.items(),
    )

    # Publie la description du robot (URDF) sur /robot_description
    robot_description = ParameterValue(
        Command(["xacro ", xacro_file]), value_type=str
    )

    robot_state_publisher_node = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        output="screen",
        parameters=[{"robot_description": robot_description, "use_sim_time": True}],
    )

    # Spawn le robot dans Gazebo à partir du topic /robot_description
    spawn_robot_node = Node(
        package="ros_gz_sim",
        executable="create",
        arguments=[
            "-topic", "/robot_description",
            "-name", "clawbot",
            "-x", "0.0", "-y", "0.0", "-z", "0.1",
        ],
        output="screen",
    )

    # Pont ROS2 <-> Gazebo pour la commande de vitesse et l'odométrie
    bridge_node = Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        arguments=[
            "/cmd_vel@geometry_msgs/msg/Twist@gz.msgs.Twist",
            "/odom@nav_msgs/msg/Odometry@gz.msgs.Odometry",
            "/tf@tf2_msgs/msg/TFMessage@gz.msgs.Pose_V",
            "/camera/image_raw@sensor_msgs/msg/Image@gz.msgs.Image",
            "/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock",
        ],
        output="screen",
    )

    return LaunchDescription(
        [
            gazebo,
            robot_state_publisher_node,
            spawn_robot_node,
            bridge_node,
        ]
    )

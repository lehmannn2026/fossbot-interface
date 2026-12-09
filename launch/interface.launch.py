from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():

    image_topic = LaunchConfiguration('image_topic')
    odom_topic = LaunchConfiguration('odom_topic')
    speed = LaunchConfiguration('speed')
    move_time = LaunchConfiguration('move_time')

    click_control = Node(
        package='fossbot_interface',
        executable='click_control',
        name='click_control',
        parameters=[{
            'image_topic': image_topic,
            'speed': ParameterValue(speed, value_type=float),
            'move_time': ParameterValue(move_time, value_type=float)
        }],
        output='screen'
    )

    dashboard = Node(
        package='fossbot_interface',
        executable='dashboard',
        name='dashboard',
        parameters=[{
            'odom_topic': odom_topic
        }],
        output='screen'
    )

    return LaunchDescription([

        DeclareLaunchArgument(
            'image_topic',
            default_value='/camera/image_raw'),

        DeclareLaunchArgument(
            'odom_topic',
            default_value='/odom'),

        DeclareLaunchArgument(
            'speed',
            default_value='0.2'),

        DeclareLaunchArgument(
            'move_time',
            default_value='2.0'),

        click_control,
        dashboard
    ])

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    scan_topic_arg = DeclareLaunchArgument(
        'scan_topic',
        default_value='/scan',
        description='Bemeneti LaserScan topic neve'
    )
    veszfek_topic_arg = DeclareLaunchArgument(
        'veszfek_topic',
        default_value='/veszfek_aktiv',
        description='Kimeneti Bool veszfek allapot topic neve'
    )
    veszfek_tavolsag_arg = DeclareLaunchArgument(
        'veszfek_tavolsag_m',
        default_value='0.8',
        description='Veszkuszob tavolsag meterben'
    )
    latoszog_fok_arg = DeclareLaunchArgument(
        'latoszog_fok',
        default_value='30.0',
        description='Elore iranyult vizsgalati fel-latoszog fokban'
    )

    veszfek_node = Node(
        package='los_bz2_veszfek',
        executable='lidar_veszfek_node',
        name='lidar_veszfek_node',
        output='screen',
        parameters=[{
            'scan_topic': LaunchConfiguration('scan_topic'),
            'veszfek_topic': LaunchConfiguration('veszfek_topic'),
            'veszfek_tavolsag_m': LaunchConfiguration('veszfek_tavolsag_m'),
            'latoszog_fok': LaunchConfiguration('latoszog_fok'),
        }]
    )

    return LaunchDescription([
        scan_topic_arg,
        veszfek_topic_arg,
        veszfek_tavolsag_arg,
        latoszog_fok_arg,
        veszfek_node,
    ])

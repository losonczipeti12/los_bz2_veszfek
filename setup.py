from glob import glob
import os
from setuptools import find_packages, setup

package_name = 'los_bz2_veszfek'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name), glob('launch/*launch.[pxy][yma]*')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Losonczi Péter',
    maintainer_email='losonczipeti12@gmail.com',
    description='Python-alapú vészfék és akadályfigyelő rendszer ROS 2-ben LiDAR szenzor és RViz Marker vizualizáció segítségével.',
    license='GNU General Public License v3.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'lidar_veszfek_node = los_bz2_veszfek.lidar_veszfek_node:main',
        ],
    },
)

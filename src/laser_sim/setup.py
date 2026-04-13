from setuptools import setup
from glob import glob
import os

package_name = 'laser_sim'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        # ament index
        (os.path.join('share', 'ament_index', 'resource_index', 'packages'),
         [os.path.join('resource', package_name)]),

        # ✅ launch 文件（关键）
        (os.path.join('share', package_name, 'launch'),
         glob(os.path.join('launch', '*.launch.py'))),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='bing',
    maintainer_email='bing@todo.todo',
    description='Laser simulation with TF and SLAM',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'laser_sim = laser_sim.laser_publisher:main',
            'pointcloud_sim = laser_sim.pointcloud_publisher:main',
            'tf_complete = laser_sim.tf_complete:main',
        ],
    },
)
import os
import glob
from setuptools import find_packages, setup

package_name = 'simple_mobile_robot'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        (
            'share/ament_index/resource_index/packages',
            ['resource/' + package_name],
        ),
        (
            os.path.join('share', package_name),
            ['package.xml'],
        ),
        (
            os.path.join('share', package_name, 'launch'),
            glob.glob('launch/*.py'),
        ),
        (
            os.path.join('share', package_name, 'urdf'),
            glob.glob('urdf/*.urdf'),
        ),
        (
            os.path.join('share', package_name, 'rviz'),
            glob.glob('rviz/*.rviz'),
        ),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='bnmit',
    maintainer_email='nanjundas111@gmail.com',
    description='Simple Mobile Robot package',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'diff_drive_sim = simple_mobile_robot.diff_drive_sim:main',
        ],
    },
)
#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Madoka Hori
# SPDX-License-Identifier: BSD-3-Clause

from setuptools import find_packages, setup

package_name = 'command_guide'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),

    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/data', ['data/commands.csv']),
    ],

    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='madoka',
    maintainer_email='s25c1099xr@chibatech.ac.jp',
    description='a package for assignment',
    license='BSD-3-Clause',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'command_guide = command_guide.command_guide_node:main',
        ],
    },
)

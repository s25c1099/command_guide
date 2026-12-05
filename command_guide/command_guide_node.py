#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Madoka Hori
# SPDX-License-Identifier: BSD-3-Clause

import csv
from pathlib import Path

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from ament_index_python.packages import get_package_share_directory


class CommandGuideNode(Node):

    def __init__(self):
        super().__init__('command_guide_node')

        self.publisher = self.create_publisher(
            String,
            '/command_results',
            10
        )

        self.subscription = self.create_subscription(
            String,
            '/command_search',
            self.search_callback,
            10
        )

        csv_path = (
            Path(get_package_share_directory('command_guide'))
            / 'data'
            / 'commands.csv'
        )

        with open(csv_path, 'r', encoding='utf-8') as file:
            self.commands = list(csv.DictReader(file, delimiter=','))

        self.get_logger().info('Command Guide Node started.')

    def search_callback(self, msg):
        keyword = msg.data.lower()
        results = []

        for command in self.commands:
            if keyword in command['keyword'].lower():
                results.append(
                    f"【{command['title']}】\n"
                    f"コマンド: {command['commands']}\n"
                    f"説明: {command['description']}"
                )

        result_msg = String()

        if results:
            result_msg.data = '\n\n'.join(results)
        else:
            result_msg.data = f'「{msg.data}」に一致するコマンドはありません。'

        self.publisher.publish(result_msg)
        self.get_logger().info(f'Searched: {msg.data}')


def main(args=None):
    rclpy.init(args=args)
    node = CommandGuideNode()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()

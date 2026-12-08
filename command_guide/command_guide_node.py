#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Madoka Hori
# SPDX-License-Identifier: BSD-3-Clause

import csv
from pathlib import Path

from ament_index_python.packages import get_package_share_directory
from command_guide.command_formatter import format_results
from command_guide.search_manager import search_commands as find_matches

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


def search_commands(commands, keyword):
    """Return formatted search results for compatibility with existing tests."""
    results, suggestions = find_matches(commands, keyword)
    return format_results(results, suggestions, keyword)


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
            self.commands = list(
                csv.DictReader(file, delimiter=',')
            )

        self.get_logger().info('Command Guide Node started.')

    def search_callback(self, msg):
        results, suggestions = find_matches(
            self.commands,
            msg.data
        )

        result_msg = String()
        result_msg.data = format_results(
            results,
            suggestions,
            msg.data
        )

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

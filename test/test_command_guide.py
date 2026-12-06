#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Madoka Hori
# SPDX-License-Identifier: BSD-3-Clause

from command_guide.command_guide_node import search_commands


# テスト用のコマンドデータ
commands = [
    {
        'keyword': 'push',
        'title': 'Gitの変更をGitHubに送信',
        'commands': 'git add -A; git commit -m "メッセージ"; git push',
        'description': '変更をリモートリポジトリに送信する'
    },
    {
        'keyword': 'build',
        'title': 'ROS 2パッケージをビルド',
        'commands': 'colcon build --packages-select パッケージ名',
        'description': '指定したROS 2パッケージをビルドする'
    }
]


def test_search_push():
    result = search_commands(commands, 'push')
    assert 'Gitの変更をGitHubに送信' in result
    assert 'git push' in result


def test_search_uppercase():
    result = search_commands(commands, 'PUSH')
    assert 'Gitの変更をGitHubに送信' in result


def test_search_partial():
    result = search_commands(commands, 'pus')
    assert 'Gitの変更をGitHubに送信' in result


def test_search_not_found():
    result = search_commands(commands, 'unknown')
    assert '一致するコマンドはありません' in result

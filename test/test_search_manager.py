#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Madoka Hori
# SPDX-License-Identifier: BSD-3-Clause

from command_guide.search_manager import search_commands


TEST_COMMANDS = [
    {
        'keyword': 'build',
        'related_keywords': 'ビルド;コンパイル;作成;colcon',
        'title': 'ROS 2パッケージをビルド',
        'commands': 'colcon build',
        'description': 'パッケージをビルドする',
        'example': 'colcon build',
        'category': 'ROS 2',
    },
    {
        'keyword': 'push',
        'related_keywords': '送信;アップロード;GitHub;プッシュ',
        'title': 'Gitの変更をGitHubに送信',
        'commands': 'git push',
        'description': '変更を送信する',
        'example': 'git push',
        'category': 'Git',
    },
]


def test_search_main_keyword():
    results, suggestions = search_commands(TEST_COMMANDS, 'build')

    assert len(results) == 1
    assert results[0]['keyword'] == 'build'
    assert suggestions == []


def test_search_related_keyword():
    results, suggestions = search_commands(TEST_COMMANDS, 'アップロード')

    assert len(results) == 1
    assert results[0]['keyword'] == 'push'
    assert suggestions == []


def test_search_similar_keyword():
    results, suggestions = search_commands(TEST_COMMANDS, 'buld')

    assert results == []
    assert 'build' in suggestions


def test_search_empty_keyword():
    results, suggestions = search_commands(TEST_COMMANDS, '')

    assert results == []
    assert suggestions == []


def test_search_no_match():
    results, suggestions = search_commands(TEST_COMMANDS, 'zzzzzz')

    assert results == []
    assert suggestions == []

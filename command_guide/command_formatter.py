#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Madoka Hori
# SPDX-License-Identifier: BSD-3-Clause

def format_results(results, suggestions, keyword):
    """Format search results for publishing."""
    if not keyword.strip():
        return '検索キーワードを入力してください。'

    if results:
        messages = []

        for command in results:
            message = (
                f"【{command['title']}】\n"
                f"カテゴリ: {command.get('category', '未分類')}\n"
                f"コマンド: {command['commands']}\n"
                f"説明: {command['description']}\n"
                f"使用例: {command.get('example', '未登録')}"
            )
            messages.append(message)

        return '\n\n'.join(messages)

    if suggestions:
        suggestion_text = '、'.join(suggestions)
        return (
            f'「{keyword}」に一致するコマンドはありません。\n'
            f'もしかして: {suggestion_text}'
        )

    return f'「{keyword}」に一致するコマンドはありません。'

#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Madoka Hori
# SPDX-License-Identifier: BSD-3-Clause

import difflib


def search_commands(commands, keyword):
    """Search commands using main and related keywords."""

    keyword = (keyword or '').strip().casefold()

    if not keyword:
        return [], []

    results = []

    for command in commands:
        main_keyword = command.get('keyword', '').strip().casefold()

        related_keywords = [
            word.strip().casefold()
            for word in command.get('related_keywords', '').split(';')
            if word.strip()
        ]

        searchable_words = [main_keyword] + related_keywords

        if any(keyword in word for word in searchable_words):
            results.append(command)

    if results:
        return results, []

    # Collect keywords for fuzzy matching.
    keyword_map = {}

    for command in commands:
        words = [command.get('keyword', '').strip()]

        words.extend(
            word.strip()
            for word in command.get('related_keywords', '').split(';')
            if word.strip()
        )

        for word in words:
            if word:
                keyword_map.setdefault(word.casefold(), word)

    # Avoid noisy suggestions for very short searches.
    if len(keyword) < 2:
        return [], []

    matched_keywords = difflib.get_close_matches(
        keyword,
        list(keyword_map.keys()),
        n=3,
        cutoff=0.5
    )

    suggestions = [
        keyword_map[word] for word in matched_keywords
    ]

    return [], suggestions

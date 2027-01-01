"""日志输出时翻译：源码里的日志保持中文，便于与上游合并。

词表在 assets/text/log/en.json，键为中文原文，占位符按出现顺序对应译文。
只改日志文本，业务查找键（节点名、区域名）不受影响。
"""

import json
import re

from one_dragon.utils import i18_utils, os_utils

_CJK = re.compile(r'[\u4e00-\u9fff]')
_PLACEHOLDER = re.compile(r'\{\}|%%|%r|%[-#0+]*\d*(?:\.\d+)?[sdfxi]')
# 不含空白和常见分隔符的中文词段，用于整句匹配不到时逐段查表
_TOKEN = re.compile(r"[^\s\[\](),:=|']*[\u4e00-\u9fff][^\s\[\](),:=|']*")
_MAX_DEPTH = 3

_exact: dict[str, str] | None = None
_templates: list[tuple[str, re.Pattern[str], str]] = []


def _load() -> dict[str, str]:
    global _exact
    if _exact is not None:
        return _exact

    path = os_utils.get_resource_path('assets', 'text', 'log', 'en.json')
    try:
        with open(path, encoding='utf-8') as f:
            data: dict[str, str] = json.load(f)
    except (OSError, ValueError):
        data = {}

    for source, target in data.items():
        if not _PLACEHOLDER.search(source):
            continue
        literals = _PLACEHOLDER.split(source)
        marks = _PLACEHOLDER.findall(source)
        pattern = re.escape(literals[0])
        for mark, literal in zip(marks, literals[1:], strict=True):
            pattern += ('%' if mark == '%%' else '(.*?)') + re.escape(literal)
        anchor = max(literals, key=len)
        _templates.append((anchor, re.compile(pattern, re.DOTALL), target))
    # 字面量越长越具体，优先匹配
    _templates.sort(key=lambda item: len(_PLACEHOLDER.sub('', item[1].pattern.replace('(.*?)', ''))), reverse=True)

    _exact = data
    return _exact


def _lookup(text: str) -> str | None:
    found = _load().get(text)
    if found is not None:
        return found
    for model in ('ui', 'game'):
        found = i18_utils.gt(text, model, 'en')
        if found != text:
            return found
    return None


def _fill(target: str, values: list[str]) -> str:
    result: list[str] = []
    last = 0
    index = 0
    for match in _PLACEHOLDER.finditer(target):
        result.append(target[last:match.start()])
        if match.group() == '%%':
            result.append('%')
        else:
            result.append(values[index] if index < len(values) else match.group())
            index += 1
        last = match.end()
    result.append(target[last:])
    return ''.join(result)


def translate(message: str, depth: int = 0) -> str:
    """把一条日志翻成英文；界面语言不是英文或查不到时原样返回。"""
    if i18_utils.get_default_lang() != 'en' or not message or not _CJK.search(message):
        return message

    found = _lookup(message)
    if found is not None:
        return found

    if depth < _MAX_DEPTH:
        for anchor, pattern, target in _templates:
            if anchor not in message:
                continue
            match = pattern.fullmatch(message)
            if match is not None:
                return _fill(target, [translate(v, depth + 1) for v in match.groups()])

    return _TOKEN.sub(lambda m: _lookup(m.group()) or m.group(), message)

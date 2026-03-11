"""
Simple in-memory semantic cache
"""

_cache = {}


def get(query):
    return _cache.get(query)


def put(query, response):
    _cache[query] = response


def exists(query):
    return query in _cache


def clear():
    _cache.clear()
# Debugging

# linting
# like ruff or pyflakes that pre identify the things that can cause error
# num + 4


# Using IDE or editors

# read errors
# 4 + 'sdfsdfsdf

# adding print() statements

# pdb -> Python debugger
"""
Python's built-in debugger allows
you to step through code,
inspect variables, and control
execution.
"""

import pdb


def add(num1, num2):
    pdb.set_trace()
    t = 4 * 5
    return num1 + num2, t


add(123, "sdf")

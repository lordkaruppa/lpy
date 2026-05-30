#!/usr/bin/env python

# this is a shebang - python ignores it as a comment as it starts with #
# but in Linux, this will instruct the OS to execute the contents of file by
# passing it to the specified interpreter

""" module.py - A Example of python module"""

# whenever a module is imported, python implicitly execute the file
# this gives option to initialize internal aspects of a module

import math

# by convention, no one should modify this variable
__counter = 0


def sumx(values: list)-> int:
    global __counter
    __counter += 1

    return sum(values)


def prodx(values: list)-> int:
    global __counter
    __counter += 1

    return math.prod(values)

    


# if the module is imported, then __name__ is set to this file's name else set to __main__
if __name__ == '__main__':
    print("I'm executed directly, so let's test the functions")

    data = [1, 2, 3, 4, 5]
    print(sumx(data))
    print(prodx(data))

    print(f'__counter = {__counter}')
else:
    print("I'm an imported module")


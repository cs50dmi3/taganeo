#!/usr/bin/env python
import os
import fnmatch

def find(name, path):
   for root, dirs, files in os.walk(path):
        if name in files:
            return os.path.join(root, name)

def find_pat(pattern, path):
    result = []
    for root, dirs, files in os.walk(path):
        for name in files:
            if fnmatch.fnmatch(name, pattern):
                result.append(os.path.join(root, name))
    return result

#find('*.txt', '/path/to/dir')
print("find name:")
print find('3A-S5EokqxpWrzrgJAXfGEp576cDJuN5GBeZ3YDibaxr1WN5cP1oASBtaedtyykyn5nPzuMZuW', '/mnt/sda1/taga/dictionary')

print("find pattern:")
print find_pat('*-j2m*PVN', '/mnt/sda1/taga/dictionary/')

print("find pattern:")
print find_pat('2K9H1-*', '/mnt/sda1/taga/dictionary/')


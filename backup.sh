#!/bin/bash

TIMESTAMP=`date +%Y%m%dT%H%M`
tar -cvf archives/backup${TIMESTAMP}.tar docs *.txt *.sh *.py 2>/dev/null 1>&2 
bzip2 archives/backup${TIMESTAMP}.tar

#archives        backup.tar  check       nltk_data       tagaworker.py
#backup8762.tar  base58.py   dictionary  processing.txt  tolower.sh
#backup.sh       base58.pyc  install.sh  readme.txt


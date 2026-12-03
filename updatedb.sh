#!/bin/bash


# updatedb --prunepaths='/bin /boot /dev /etc /home /lib /lib64 /opt /proc /root /root /sbin /srv /sys /tmp /usr /var' --localuser=user --output=/mnt/sda1/taga/locate_t.db

# updatedb --localpaths='/mnt/sda1/taga'  --prunepaths='/bin /boot /dev /etc /home /lib /lib64 /opt /proc /root /root /sbin /srv /sys /tmp /usr /var' --localuser=user --output=/mnt/sda1/taga/locate_t.db


updatedb -U /mnt/sda1/taga -o /mnt/sda1/taga/updatedb.db

#to use with two database files, you can use two directories:
# locate -d /home/user/dbfile1 -d /home/user/dbfile2 searchstring

#to create two database files, use these commands:
# updatedb -l 0 -U /home -o /home/user/home_dbfile
# updatedb -l 0 -U /data -o /home/user/data_dbfile

# locate -d /home/user/home_dbfile -d /home/user/data_dbfile MyAwesomeFileName



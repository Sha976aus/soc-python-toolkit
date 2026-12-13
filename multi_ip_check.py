# -*- coding: utf-8 -*-
"""
Created on Thu Nov 26 05:23:05 2026

@author: shaha
"""

failed_logins=[1,5,2,8,0]
print(failed_logins)
for attempts in failed_logins:
    print(attempts)
limit=3
for attempts in failed_logins:
    if attempts>= limit:
        print(f"BLOCK:{attempts} failed logins")
    elif attempts==2:
        print(f"WARNING:{attempts} failed logins")
    else:
        print(f"ALLOW:{attempts} failed logins")
        
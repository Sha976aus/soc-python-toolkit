# -*- coding: utf-8 -*-
"""
Created on Fri Dec 11 10:08:11 2026

@author: shaha
"""
login_attempts =[
    "203.0.113.45",
    "198.51.100.7",
    "203.0.113.45",
    "192.0.2.10",
    "203.0.113.45",
    "192.0.2.10",
    "203.0.113.45"]
failed_logins ={}
for ip in login_attempts:
    if ip in failed_logins:
        failed_logins[ip]=failed_logins[ip] + 1
    else:
        failed_logins[ip] =1
print(failed_logins)
limit=3
for ip , count in failed_logins.items():
    if count >=limit:
        print(f"BLOCK:{ip} had {count} failed logins")
    elif count == 2:
        print(f"WARNING:{ip} has {count} failed logins - watching")
    else:
        print(f"ALLOW: {ip} is fine")


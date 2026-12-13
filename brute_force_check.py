# -*- coding: utf-8 -*-
"""
Created on Mon Nov 23 23:13:00 2026

@author: shaha
"""

ip="203.0.113.45"
failed_attempts=2
limit=3
if failed_attempts>=limit:
    print(f"BLOCK:{ip} had {failed_attempts} failed logins")
elif failed_attempts ==2:
    print(f"WARNING:{ip} has {failed_attempts} failed logins - watching")
else:
    print(f"ALLOW:{ip} is fine")
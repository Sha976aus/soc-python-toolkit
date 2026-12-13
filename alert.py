# -*- coding: utf-8 -*-
"""
Created on Fri Nov 20 10:50:56 2026

@author: shaha
"""

ip="203.0.113.45"
print(ip)
port=22
print(port)
failed_attempts=57
print(failed_attempts)
threat_score=9.2
print(threat_score)
blocked=True
print(blocked)
print(f"ALERT:{ip} hit port {port} with {failed_attempts} failed logins {threat_score}. Blocked:{blocked}")

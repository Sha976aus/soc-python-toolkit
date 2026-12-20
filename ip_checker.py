def check_ip(ip,count):
    if count >=3:
        print("Block")
    else:
        print("Allow")
failed_logins={}
with open ("logins.txt") as file:
    for line in file:
        ip=line.strip()
        if ip in failed_logins:
            failed_logins[ip]=failed_logins[ip] +1
        else:
            failed_logins[ip]=1
print(failed_logins)
for ip, count in failed_logins.items () :
    check_ip(ip,count)
   
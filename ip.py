import time
import json
import os
import hashlib
import traceback

iproot = "ip/"
ipsname = "ip.txt"
if not os.path.exists("ip"):
    os.makedirs("ip")

def save_ips(ips):
    with open(iproot + ipsname, 'w') as json_file:
        json.dump(ips, json_file)

def read_ips():
    if os.path.exists(iproot + ipsname):
        with open(iproot + ipsname, 'r') as json_file:
            try:
                return json.load(json_file)
            except Exception:
                traceback.print_exc()
    return []


if __name__ == '__main__':
    a = read_ips()
    b = ["123","456"]
    save_ips(b)
    f =  read_ips()
    print("保存完毕")

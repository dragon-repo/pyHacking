import subprocess
import argparse
import sys

def get_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("-i", "--interface", help="interface to use", dest="interface", required=True)
    parser.add_argument("-m", "--mac", help="new MAC address", dest="mac", required=True)
    return parser.parse_args()

def mac_changer(_interface, _new_mac):
    print(f"[+] Changing the MAC address of {_interface}.")

    result = subprocess.run(["ifconfig", _interface, "down"], capture_output=True)
    if result.returncode != 0:
        print(f"[-] Failed to change MAC address.")
        print(f"[-] Error: {result.stderr}")
        sys.exit(result.returncode)

    result = subprocess.run(["ifconfig", _interface, "hw", "ether", _new_mac], capture_output=True)
    if result.returncode != 0:
        print(f"[-] Failed to change MAC address.")
        print(f"[-] Error: {result.stderr}")
        sys.exit(result.returncode)
    else:
        print(f"[+] MAC address changed successfully.")
        result = subprocess.run(["ifconfig", _interface, "up"], capture_output=True)
        if result.returncode != 0:
            print(f"[-] Error: {result.stderr}")


args = get_args()
interface = args.interface
new_mac = args.mac
mac_changer(interface, new_mac)

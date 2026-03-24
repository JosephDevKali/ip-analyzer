#!/usr/bin/env python3

import ipaddress
import requests
import argparse
import time
import os
from colorama import Fore, Style, init
from pyfiglet import Figlet

init(autoreset=True)

# ========== BANNER ==========
def animated_banner(text="JosephDev"):
    f = Figlet(font="slant")
    banner = f.renderText(text)

    for line in banner.split("\n"):
        print(Fore.CYAN + line)
        time.sleep(0.05)

# ========== CLEAR SCREEN ==========
def clear():
    os.system("clear")

# ========== IP CLASS ==========
def get_ip_class(ip):
    first_octet = int(ip.split(".")[0])

    if 1 <= first_octet <= 126:
        return "Class A"
    elif 128 <= first_octet <= 191:
        return "Class B"
    elif 192 <= first_octet <= 223:
        return "Class C"
    elif 224 <= first_octet <= 239:
        return "Class D (Multicast)"
    elif 240 <= first_octet <= 255:
        return "Class E (Experimental)"
    return "Unknown"

# ========== SUBNET ==========
def get_default_subnet(ip_class):
    return {
        "Class A": ("255.0.0.0", "/8"),
        "Class B": ("255.255.0.0", "/16"),
        "Class C": ("255.255.255.0", "/24"),
    }.get(ip_class, ("N/A", "N/A"))

# ========== BASIC INFO ==========
def get_ip_info(ip):
    try:
        ip_obj = ipaddress.ip_address(ip)

        ip_class = get_ip_class(ip)
        subnet, cidr = get_default_subnet(ip_class)

        return {
            "IP Address": ip,
            "Version": ip_obj.version,
            "Class": ip_class,
            "Subnet Mask": subnet,
            "CIDR": cidr,
            "Private": ip_obj.is_private,
            "Public": not ip_obj.is_private,
            "Loopback": ip_obj.is_loopback,
            "Multicast": ip_obj.is_multicast,
            "Reserved": ip_obj.is_reserved,
        }

    except ValueError:
        return {"Error": "Invalid IP address"}

# ========== GEO INFO ==========
def get_geo_info(ip):
    try:
        res = requests.get(f"http://ip-api.com/json/{ip}", timeout=5)
        data = res.json()

        return {
            "Country": data.get("country"),
            "Country Code": data.get("countryCode"),
            "Region": data.get("regionName"),
            "City": data.get("city"),
            "ZIP": data.get("zip"),
            "ISP": data.get("isp"),
        }
    except:
        return {"Error": "Geo lookup failed"}

# ========== PRINT ==========
def print_section(title, data, color):
    print(color + f"\n=== {title} ===")
    for k, v in data.items():
        print(Fore.WHITE + f"{k}: " + Fore.YELLOW + str(v))

# ========== MAIN ==========
def main():
    parser = argparse.ArgumentParser(description="IP Analyzer Tool")
    parser.add_argument("ip", nargs="?", help="IP address to analyze")
    args = parser.parse_args()

    clear()
    animated_banner()

    ip = args.ip if args.ip else input(Fore.GREEN + "\nEnter IP: ")

    basic = get_ip_info(ip)
    geo = get_geo_info(ip)

    print_section("IP ANALYSIS", basic, Fore.GREEN)
    print_section("GEO INFO", geo, Fore.MAGENTA)

# ========== RUN ==========
if __name__ == "__main__":
    main()

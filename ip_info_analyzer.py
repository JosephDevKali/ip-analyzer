import ipaddress
import requests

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
    else:
        return "Unknown"

def get_default_subnet(ip_class):
    return {
        "Class A": ("255.0.0.0", "/8"),
        "Class B": ("255.255.0.0", "/16"),
        "Class C": ("255.255.255.0", "/24"),
    }.get(ip_class, ("N/A", "N/A"))

def get_ip_info(ip):
    try:
        ip_obj = ipaddress.ip_address(ip)

        ip_class = get_ip_class(ip)
        subnet, cidr = get_default_subnet(ip_class)

        info = {
            "IP Address": ip,
            "Version": ip_obj.version,
            "Class": ip_class,
            "Default Subnet Mask": subnet,
            "CIDR": cidr,
            "Private": ip_obj.is_private,
            "Public": not ip_obj.is_private,
            "Loopback": ip_obj.is_loopback,
            "Multicast": ip_obj.is_multicast,
            "Reserved": ip_obj.is_reserved,
        }

        return info

    except ValueError:
        return {"Error": "Invalid IP address"}

def get_geo_info(ip):
    try:
        response = requests.get(f"http://ip-api.com/json/{ip}")
        data = response.json()

        return {
            "Country": data.get("country"),
            "Country Code": data.get("countryCode"),
            "Region": data.get("regionName"),
            "City": data.get("city"),
            "ZIP": data.get("zip"),
            "ISP": data.get("isp"),
        }
    except:
        return {"Geo Error": "Could not fetch location"}

def analyze_ip(ip):
    basic_info = get_ip_info(ip)
    geo_info = get_geo_info(ip)

    print("\n===== IP ANALYSIS =====")
    for k, v in basic_info.items():
        print(f"{k}: {v}")

    print("\n===== GEO INFO =====")
    for k, v in geo_info.items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    ip = input("Enter an IP address: ").strip()
    analyze_ip(ip)

import subprocess
import re
import requests

# No-IP credentials
USERNAME = "YourUsername" # Replace with your No-IP username 
PASSWORD = "YourPassword" # Replace with your No-IP password
HOSTNAME = "yourhostname.no-ip.org"  # Replace with your No-IP hostname

def get_ipv6():
    output = subprocess.check_output("ipconfig", text=True)

    # Find global IPv6 addresses (ignore fe80:: link-local)
    matches = re.findall(r"IPv6 Address[^\:]*:\s*([0-9a-fA-F:]+)", output)

    for ip in matches:
        if not ip.lower().startswith("fe80"):
            return ip

    return None

ipv6 = get_ipv6()

if not ipv6:
    print("No IPv6 address found")
    exit()

print("Current IPv6:", ipv6)

url = (
    f"https://dynupdate.no-ip.com/nic/update"
    f"?hostname={HOSTNAME}"
    f"&myip={ipv6}"
)

response = requests.get(
    url,
    auth=(USERNAME, PASSWORD),
    headers={"User-Agent": "Python-NoIP-Updater/1.0"}
)

print(response.text)

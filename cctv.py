#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import requests
import re

# Git pull for update
print('Checking for updates...')
os.system('git pull')
os.system('clear')

# Colors
black = "\033[0;30m"
red = "\033[0;31m"
green = "\033[0;32m"
yellow = "\033[0;33m"
blue = "\033[0;34m"
purple = "\033[0;35m"
cyan = "\033[0;36m"
white = "\033[0;37m"
reset = "\033[0m"

# New Stylish Logo
print(green + '''
╔══════════════════════════════════════════╗
║   ██████╗ ██████╗ ████████╗██╗   ██╗    ║
║   ██╔══██╗██╔══██╗╚══██╔══╝██║   ██║    ║
║   ██████╔╝██████╔╝   ██║   ██║   ██║    ║
║   ██╔══██╗██╔═══╝    ██║   ╚██╗ ██╔╝    ║
║   ██║  ██║██║        ██║    ╚████╔╝     ║
║   ╚═╝  ╚═╝╚═╝        ╚═╝     ╚═══╝      ║
║                                          ║
║       Public CCTV Directory Viewer       ║
╚══════════════════════════════════════════╝
''' + reset)

print(cyan + "          Developed By : ♡Rnasaks♡" + reset)
print(red + "~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~" + reset)
print(blue + "Telegram Group : https://t.me/cybarghost2" + reset)
print(red + "~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n" + reset)

# Updated country list with Bangladesh, India, Nepal
countries = [
    "US", "JP", "IT", "KR", "FR", "DE", "TW", "RU", "GB", "NL",
    "CZ", "TR", "AT", "CH", "ES", "CA", "SE", "IL", "PL", "IR",
    "NO", "RO", "IN", "BE", "BR", "BG", "ID", "DK", "AR", "MX",
    "FI", "CN", "ZA", "SK", "HU", "IE", "EG", "TH", "UA", "RS",
    "HK", "GR", "PT", "LV", "SG", "IS", "MY", "CO", "TN", "EE",
    "DO", "SI", "EC", "LT", "PS", "NZ", "BD", "PA", "MD", "NI",  # BD = Bangladesh added
    "MT", "TT", "SA", "HR", "CY", "AE", "KZ", "KW", "VE", "GE",
    "ME", "SV", "LU", "CW", "PR", "CR", "BY", "AL", "LI", "BA",
    "PY", "PH", "FO", "GT", "NP", "PE", "UY", "AD"  # NP = Nepal added
]

# Menu Print
print(green + "1) United States     23) India" + reset)
print("2) Japan             24) Belgium")
print("3) Italy             25) Brazil")
print("4) Korea             26) Bulgaria")
print("5) France            27) Indonesia")
print("6) Germany           28) Denmark")
print("7) Taiwan            29) Argentina")
print("8) Russian Fed.      30) Mexico")
print("9) United Kingdom    31) Finland")
print("10) Netherlands      32) China")
print("")
print(yellow + "11) Czech Republic   33) South Africa" + reset)
print("12) Turkey           57) Bangladesh")
print("13) Austria          84) Nepal")
print("14) Switzerland")
print("15) Spain")
print("16) Canada")
print("17) Sweden")
print("18) Israel")
print("19) Iran")
print("20) Poland")
print("21) Norway")
print("22) Romania")
print("")
print(purple + "0) Exit              99) Subscribe Channel" + reset)
print("")

try:
    num = int(input(cyan + "OPTIONS ➤ " + reset))
    
    if num == 0:
        print(red + "Exiting... Stay Safe!" + reset)
        exit()
    if num == 99:
        print(yellow + "Thanks for supporting! Join: https://t.me/cybarghost2" + reset)
        exit()
    
    if num not in range(1, len(countries) + 1):
        print(red + "Invalid option! Please choose a valid number." + reset)
        exit()

    country_code = countries[num - 1]
    country_name = {
        "US": "United States", "IN": "India", "BD": "Bangladesh", "NP": "Nepal"
    }.get(country_code, country_code)

    print(f"\n{yellow}Searching for cameras in: {country_name} ({country_code}){reset}\n")

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    url = f"http://www.insecam.org/en/bycountry/{country_code}/"
    res = requests.get(url, headers=headers)
    
    if res.status_code != 200 or "No cameras found" in res.text:
        print(red + f"No public cameras found for {country_name} at this moment." + reset)
        exit()

    # Find total pages
    try:
        last_page = int(re.findall(r'pagenavigator\("\?page=", (\d+)', res.text)[0])
    except:
        last_page = 1

    print(green + f"Found {last_page} page(s). Scraping IPs...\n" + reset)

    ip_list = []
    for page in range(1, last_page + 1):
        page_url = f"{url}?page={page}"
        res = requests.get(page_url, headers=headers)
        ips = re.findall(r"http://\d+\.\d+\.\d+\.\d+:\d+", res.text)
        for ip in ips:
            clean_ip = ip.replace("http://", "")
            ip_list.append(clean_ip)
            print(green + clean_ip + reset)

    print(f"\n{cyan}Total {len(ip_list)} camera(s) found in {country_name}.{reset}")

except Exception as e:
    print(red + f"Error: Something went wrong. Maybe no cameras or site changed." + reset)
finally:
    print("\n" + yellow + "Done. Stay ethical! ♡" + reset)
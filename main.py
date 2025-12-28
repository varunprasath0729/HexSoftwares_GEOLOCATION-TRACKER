import os
import time as t

# Import modules with automatic installation if missing
try:
    import requests
except ImportError:
    os.system("pip install requests")
    import requests

try:
    import colorama
except ImportError:
    os.system("pip install colorama")
    import colorama

try:
    import pyfiglet
except ImportError:
    os.system("pip install pyfiglet")
    import pyfiglet

from colorama import *
from colorama import init
init(autoreset=True)  # Automatically reset colors after print

auth = '1840e53e-0a8b-4d4d-b4e6-4d34d1033d91'

# Cross-platform clear
def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

t.sleep(2)
clear_screen()

# Main loop function
def loop():
    head = pyfiglet.figlet_format("__")
    clear_screen()
    print(Fore.GREEN + head)
    print(Fore.GREEN + """    
██╗     ██╗██╗   ██╗███████╗
██║     ██║██║   ██║██╔════╝
██║     ██║██║   ██║█████╗  
██║     ██║╚██╗ ██╔╝██╔══╝  
███████╗██║ ╚████╔╝ ███████╗
╚══════╝╚═╝  ╚═══╝  ╚══════╝ V1.03                                                                                                                                              
   ┌┬┐┬─┐┌─┐┌─┐┬┌─┌─┐┬─┐
    │ ├┬┘├─┤│  ├┴┐├┤ ├┬┘
    ┴ ┴└─┴ ┴└─┘┴ ┴└─┘┴└─                                                                                                                                                       
 ==============================================
[+]Author  : Varun Prasath                
[+]GitHub  : https://github.com/luciferbigbrother
 ==============================================""")
    print(Fore.GREEN + """
    Type "show" to show all commands """)

    # Track function
    def track():
        tip = input(Fore.MAGENTA + "input > " + Style.RESET_ALL)
        if tip == "help":
            print(Fore.BLUE + """
            show :  Its Display all commands
            iptracker :  This is used for tracking an IP address
            help :  Its display how to use this tool
            exit : For quitting IP tracker
            update:  Its update Ip-Tracker automatically 
            """)
            track()
        elif tip == "show":
            print(Fore.BLUE + """
            These are the available commands
            help
            show
            exit
            iptracker
            update
            """)
            track()
        elif tip == "exit":
            print(Fore.YELLOW + "Thanks for using my tool\nIf you find any error, do not hesitate to message me on WhatsApp")
            exit()
        elif tip == "iptracker":
            print(Fore.GREEN + "________________________________Track Ip____________________________\n")
            ip = input(Fore.YELLOW + Back.RED + "Enter IP Address : " + Style.RESET_ALL + "")
            print(Fore.CYAN + " Fetching data from " + ip)

            # Function to get IP location
            def get_location():
                ip_address = ip
                response = requests.get(f'https://ipapi.co/{ip_address}/json/').json()
                location_data = {
                    "Ip Address": ip_address,
                    "city": response.get("city"),
                    "region": response.get("region"),
                    "country": response.get("country_name"),
                    "Ip Address Type": response.get("version"),
                    "Region Code": response.get("region_code"),
                    "Postal Code": response.get("postal"),
                    "Latitude": response.get("latitude"),
                    "Longitude": response.get("longitude"),
                    "TimeZone": response.get("timezone"),
                    "Country code": response.get("country_calling_code"),
                    "Currency": response.get("currency"),
                    "Currency Name": response.get("currency_name"),
                    "Languages": response.get("languages"),
                    "Country Area": response.get("country_area"),
                    "Population": response.get("country_population"),
                    "ASN": response.get("asn"),
                    "Organization": response.get("org")
                }
                latitude = response.get("latitude")
                longitude = response.get("longitude")
                global url
                url = f"https://google.com/maps/place/{latitude},{longitude}/@{latitude},{longitude},16z"
                return location_data

            print(Fore.YELLOW, get_location())
            print(Fore.YELLOW + "\nGoogle Maps: " + Fore.GREEN + url)
            opn = "start " + url if os.name == "nt" else "xdg-open " + url
            map_open = input(Fore.CYAN + "\n\nDo you want to open location on Google Maps? [yes/no]: " + Style.RESET_ALL)
            if map_open.lower() == "yes":
                os.system(opn)

            track()
        elif tip == "update":
            print(Fore.GREEN + "Updating Ip Tracker...")
            os.system("""
            cd
            rm -f -r Ip-Tracker
            git clone https://github.com/akashblackhat/Ip-Tracker.git
            """)
            print(Fore.BLUE + """Now type the following command
            cd $HOME
            cd Ip-Tracker
            python3 tracker.py
            """)
            exit()
        else:
            print(Fore.RED + "Invalid Command!")
            t.sleep(2)
            track()

    track()

    # Ask if user wants to track another IP
    cont = input("\n\n" + Fore.YELLOW + Back.RED + "Would you like to track another IP address? [y/n] " + Style.RESET_ALL + " ")
    if cont.lower() == "y":
        loop()
    else:
        exit()

# Start program
loop()
# HAPPY HACKING

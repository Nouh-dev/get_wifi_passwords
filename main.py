import subprocess
import re

command = subprocess.run(["netsh", "wlan", "show", "profiles"], capture_output=True).stdout.decode()

profails_names = (re.findall(r"All User Profile\s*:\s*(.*)\r", command))


wifi_list = []

if profails_names:
    for name in profails_names:

        wifi_profail = {}

        profail_info = subprocess.run(["netsh", "wlan", "show", "profiles", name], capture_output=True).stdout.decode()

        if re.search(r"Security key\s:\s*Absent", profail_info):
            continue
        else:

            wifi_profail["ssid"] = name

            profail_info_pass = subprocess.run(["netsh", "wlan", "show", "profiles", name, "key=clear"], capture_output=True).stdout.decode()

            password = re.search("Key Content            : (.*)\r", profail_info_pass)

            if password == None:
                wifi_profail["Password"] = None
            else:
                wifi_profail["Password"] = password[1]

            wifi_list.append(wifi_profail)


    for x in range(len(wifi_list)):
        print("WiFi Name:", wifi_list[x]["ssid"])
        print("Password:", wifi_list[x]["Password"])
        print("-"*40)

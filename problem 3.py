network_keys = {
    'Smart': ['13', '14', '20', '21', '28', '29', '30'],
    'TNT': ['09', '10', '11', '12', '18', '19'],
    'Sun': ['22', '23', '32', '33'],
    'Globe': ['15', '16', '17', '25', '26', '27'],
    'TM': ['03', '04', '05', '06', '07'],
    'Red': ['01', '02', '24'],
    'Dito': ['91', '92', '93', '94', '95', '96', '97', '98']
}

prefix_networks = {
    '0905': 'TM',
    '0906': 'TM',
    '0920': 'TM',
    '0917': 'Globe',
    '0994': 'Globe',
    '0997': 'Globe',
    '0907': 'Smart',
    '0921': 'Smart',
    '0922': 'Smart',
    '0931': 'Smart'
}

mobile_number = input("Enter a mobile number: ").replace(" ", "")

if len(mobile_number) != 11:
    print("Invalid mobile number")
elif not mobile_number.startswith("09"):
    print("Invalid mobile number")
else:
    prefix = mobile_number[:4]
    key_digits = mobile_number[2:4]

   
    if prefix in prefix_networks:
        print(f"The network of the mobile number is {prefix_networks[prefix]}")
    else:
     
        found = False
        for network, keys in network_keys.items():
            if key_digits in keys:
                print(f"The network of the mobile number is {network}")
                found = True
                break
        if not found:
            print("Unknown network")
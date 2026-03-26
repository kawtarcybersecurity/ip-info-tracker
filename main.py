import requests

def get_ip_info(ip_address=""):
    try:
        # Using a public API to get IP information
        url = f"https://ipapi.co/{ip_address}/json/"
        response = requests.get(url)
        data = response.json()
        
        if "error" in data:
            print(f"Error: {data['reason']}")
            return

        print("-" * 30)
        print(f"IP Address: {data.get('ip')}")
        print(f"City:       {data.get('city')}")
        print(f"Region:     {data.get('region')}")
        print(f"Country:    {data.get('country_name')}")
        print(f"ISP:        {data.get('org')}")
        print(f"Location:   {data.get('latitude')}, {data.get('longitude')}")
        print("-" * 30)
        
    except Exception as e:
        print(f"Something went wrong: {e}")

if __name__ == "__main__":
    target = input("Enter IP Address (or press Enter for yours): ")
    get_ip_info(target)

import requests

def load_payloads():
    with open("payloads.txt", "r") as file:
        return file.read().splitlines()

def is_vulnerable(response):
    errors = [
        "you have an error in your sql syntax",
        "warning: mysql",
        "unclosed quotation mark",
        "quoted string not properly terminated"
    ]
    for error in errors:
        if error.lower() in response.text.lower():
            return True
    return False

def scan_url(url):
    payloads = load_payloads()
    
    print(f"\n[+] Scanning URL: {url}\n")
    
    for payload in payloads:
        test_url = f"{url}{payload}"
        
        try:
            response = requests.get(test_url)
            
            if is_vulnerable(response):
                print(f"[!!!] Vulnerable to SQL Injection!")
                print(f"[PAYLOAD]: {payload}")
                print(f"[URL]: {test_url}\n")
                return
            
            else:
                print(f"[OK] Tested payload: {payload}")
        
        except Exception as e:
            print(f"[ERROR]: {e}")

    print("\n[-] No SQL Injection vulnerability found.")

if __name__ == "__main__":
    target = input("Enter target URL (e.g., http://testphp.vulnweb.com/listproducts.php?cat=): ")
    scan_url(target)
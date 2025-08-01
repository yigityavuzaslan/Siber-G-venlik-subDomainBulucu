import requests
##siber güvenlik için kullanılır bu uygulama

def make_request(url):
    try:
        return requests.get(url)
    except requests.exceptions.ConnectionError:
        pass


target_input= "google.com"

with open("subdomainlister.txt","r") as subdomain_list:
    for word in subdomain_list:
        word=word.strip()  ##boslukları sildi
        print(word)
        url="https://" + word + "." + target_input
        response = make_request(url)
        print(response)
        if response:                             ##is not None demek zaten bu
            print("Found subdomain --->" + url)








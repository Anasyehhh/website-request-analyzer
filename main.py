from url_parser import parse_url

url = input("Enter URL: ")

data = parse_url(url)

if data:
    for key, value in data.items():
        print(f"{key} : {value}")
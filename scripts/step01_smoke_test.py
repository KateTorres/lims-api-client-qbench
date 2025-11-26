import requests

def main():
    url = "https://jsonplaceholder.typicode.com/posts/1"
    response = requests.get(url)

    print("Status:", response.status_code)
    print("JSON:", response.json())

if __name__ == "__main__":
    main()

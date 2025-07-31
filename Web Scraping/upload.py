import json
import requests

# Load cleaned books from file
with open("productivity_books.json") as f:
    books = json.load(f)


# Upload books using API
def upload_books(book_list, token):
    api_url = "http://test0.gpstrack.in:2090/api/book/create"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {token}",
    }

    for index, book in enumerate(book_list):
        response = requests.post(api_url, headers=headers, data=json.dumps(book))
        print(
            f"[{index+1}/{len(book_list)}] Uploading '{book['bookName']}' => Status: {response.status_code}"
        )
        if response.status_code != 200:
            print("Error:", response.text)

# Run
if __name__ == "__main__":
    token = input("Enter Firebase token: ").strip()
    upload_books(books, token)

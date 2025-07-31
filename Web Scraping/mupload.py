import json
import requests

# Load books from JSON file
with open("motivational_books.json") as f:
    books = json.load(f)

# Remove duplicates based on bookName + authorName
def remove_duplicates(book_list):
    seen = set()
    unique_books = []
    for book in book_list:
        key = (
            book["bookName"].strip().lower(),
            tuple([author.strip().lower() for author in book["authorName"]]),
        )
        if key not in seen:
            seen.add(key)
            unique_books.append(book)
    return unique_books

# Clean and prepare each book object
def clean_book_data(book_list):
    cleaned = []
    for book in book_list:
        book_copy = dict(book)

        # Remove unnecessary fields
        book_copy.pop("bookId", None)
        book_copy.pop("completedPages", None)

        # Ensure required fields exist
        book_copy.setdefault("description", "")
        book_copy.setdefault("thumbnail", "")

        # Set default tag
        book_copy["bookTag"] = "Motivational"  # or use ["Motivational"] if your backend expects an array

        cleaned.append(book_copy)
    return cleaned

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

# Run main
if __name__ == "__main__":
    token = input("Enter Firebase token: ").strip()
    unique_books = remove_duplicates(books)
    cleaned_books = clean_book_data(unique_books)
    upload_books(cleaned_books, token)

import requests
import json
import time

# Your exclusion list (ISBNs to avoid)
excluded_isbns = {
    "0451526538", "9780140449266", "9780141439600", "9780143128540", "9780061120084",
    "9780439023528", "9780316769488", "9780060256654", "9780679783272", "9780743273565",
    "9781982137274", "9780385472579", "9781594480003", "9780553382563", "9781501128035",
    "9780307278449", "9780062316097", "9780812981605", "9780316015844", "9780525559474",
    "9780747532743", "9780316769174", "9780312454289", "9780446310789", "9780060850524",
    "9780374533557", "9781594200090", "9780345803481", "9780142437230", "9780060935467",
    "9780307387890", "9781451673319", "9780679732761", "9780380730407", "9780062024038",
    "9780143038412", "9780307743658", "9780804172448", "9780671027032", "9780345803498",
    "9780743482745", "9780140449136", "9780316769488", "9780451524933", "9780061122415",
    "9780062315007", "9780142437179", "9780143039433", "9780142437339", "9780142437247",
    "9780142437292", "9780307476464", "9780141439518", "9780307949487", "9780553380163"
}

# Open Library subject endpoint (motivational books)
subject_url = "https://openlibrary.org/subjects/motivation.json?limit=100"

# Fetch motivational books metadata
res = requests.get(subject_url)
books_raw = res.json().get("works", [])

# Collect unique ISBNs from the works
isbn_list = []
for work in books_raw:
    if "cover_edition_key" in work:
        olid = work["cover_edition_key"]
        edition_data = requests.get(f"https://openlibrary.org/books/{olid}.json").json()
        isbns = edition_data.get("isbn_13", []) + edition_data.get("isbn_10", [])
        for isbn in isbns:
            if isbn not in excluded_isbns:
                isbn_list.append(isbn)
    if len(isbn_list) >= 50:
        break
    time.sleep(0.2)  # avoid rate limit

# Fetch detailed data for selected ISBNs
output = []

def fetch_book(isbn, index):
    url = f"https://openlibrary.org/api/books?bibkeys=ISBN:{isbn}&format=json&jscmd=data"
    res = requests.get(url)
    if res.status_code == 200:
        data = res.json()
        book_data = data.get(f"ISBN:{isbn}")
        if book_data:
            return {
                "bookId": f"book_{index:03}",
                "bookName": book_data.get("title", ""),
                "authorName": [a["name"] for a in book_data.get("authors", [])],
                "description": book_data.get("notes", ""),
                "thumbnail": book_data.get("cover", {}).get("medium", ""),
                "totalPages": book_data.get("number_of_pages", 0),
                "completedPages": []
            }
    return None

for i, isbn in enumerate(isbn_list[:50], 1):
    book = fetch_book(isbn, i)
    if book:
        output.append(book)
    time.sleep(0.25)

# Save to JSON
with open("motivational_books.json", "w", encoding="utf-8") as f:
    json.dump(output, f, indent=2, ensure_ascii=False)

print(f"✅ Done. Fetched {len(output)} motivational books.")


'''about [DONT PASTE THIS!!!!!!!]
Here is a full explanation of your Python script that fetches **motivational books** using the Open Library API and saves the results to a JSON file:

---

### ✅ **Objective of the Script**

The script:

1. Fetches motivational books from Open Library.
2. Filters out books with unwanted ISBNs (`excluded_isbns`).
3. Retrieves detailed book information (title, author, pages, etc.).
4. Saves a list of up to **50 motivational books** in `motivational_books.json`.

---

### 🧾 Step-by-Step Breakdown

#### 1. **Imports and Setup**

```python
import requests
import json
import time
```

* `requests` for HTTP calls.
* `json` for handling JSON data.
* `time` to add delay between API calls (avoids rate limits).

---

#### 2. **Excluded ISBN List**

```python
excluded_isbns = { "0451526538", "9780140449266", ... }
```

* A set of ISBNs to **ignore** during scraping. This avoids duplicate or irrelevant books.

---

#### 3. **Fetch Motivational Book Metadata**

```python
subject_url = "https://openlibrary.org/subjects/motivation.json?limit=100"
res = requests.get(subject_url)
books_raw = res.json().get("works", [])
```

* Calls the Open Library **"Motivation" subject endpoint** to get up to 100 books.
* Extracts the `"works"` list from the response.

---

#### 4. **Extract Valid ISBNs**

```python
isbn_list = []
for work in books_raw:
    if "cover_edition_key" in work:
        olid = work["cover_edition_key"]
        edition_data = requests.get(f"https://openlibrary.org/books/{olid}.json").json()
        isbns = edition_data.get("isbn_13", []) + edition_data.get("isbn_10", [])
        for isbn in isbns:
            if isbn not in excluded_isbns:
                isbn_list.append(isbn)
    if len(isbn_list) >= 50:
        break
    time.sleep(0.2)
```

* Loops through the 100 motivational books.
* For each book, gets its **OLID** (`cover_edition_key`).
* Fetches the edition info using the OLID.
* Extracts `isbn_13` and `isbn_10` numbers.
* Filters out ISBNs in the `excluded_isbns` set.
* Collects up to **50 ISBNs**.
* Adds a short delay (`time.sleep(0.2)`) between requests to avoid being blocked.

---

#### 5. **Define Fetch Function for Each ISBN**

```python
def fetch_book(isbn, index):
    url = f"https://openlibrary.org/api/books?bibkeys=ISBN:{isbn}&format=json&jscmd=data"
    res = requests.get(url)
    if res.status_code == 200:
        data = res.json()
        book_data = data.get(f"ISBN:{isbn}")
        if book_data:
            return {
                "bookId": f"book_{index:03}",
                "bookName": book_data.get("title", ""),
                "authorName": [a["name"] for a in book_data.get("authors", [])],
                "description": book_data.get("notes", ""),
                "thumbnail": book_data.get("cover", {}).get("medium", ""),
                "totalPages": book_data.get("number_of_pages", 0),
                "completedPages": []
            }
    return None
```

* Fetches **detailed metadata** for a single ISBN using Open Library's `api/books` endpoint.
* Returns a dictionary with:

  * `bookId`: a formatted ID like `book_001`
  * `bookName`, `authorName` (list), `description`, `thumbnail`, `totalPages`
  * `completedPages`: set to an empty list (can be filled later).

---

#### 6. **Fetch Data for All Valid ISBNs**

```python
output = []

for i, isbn in enumerate(isbn_list[:50], 1):
    book = fetch_book(isbn, i)
    if book:
        output.append(book)
    time.sleep(0.25)
```

* Calls `fetch_book()` for each of the collected ISBNs.
* Limits to first 50 ISBNs.
* Adds a delay (`0.25s`) between each request.

---

#### 7. **Save Result to File**

```python
with open("motivational_books.json", "w", encoding="utf-8") as f:
    json.dump(output, f, indent=2, ensure_ascii=False)
```

* Saves the full list of books to a file named `motivational_books.json`.

---

#### 8. **Print Completion**

```python
print(f"✅ Done. Fetched {len(output)} motivational books.")
```

* Displays how many books were saved.

---

### 🔚 Final Output Example (one item):

```json
{
  "bookId": "book_001",
  "bookName": "The Power of Habit",
  "authorName": ["Charles Duhigg"],
  "description": "Some details about the book...",
  "thumbnail": "http://.../cover.jpg",
  "totalPages": 371,
  "completedPages": []
}
```

---

### 📝 Summary

| Step                   | Action                            |
| ---------------------- | --------------------------------- |
| Get motivational books | From Open Library’s subject list  |
| Extract ISBNs          | Avoid excluded ones, get max 50   |
| Fetch book details     | Title, author, pages, cover, etc. |
| Save to JSON           | As `motivational_books.json`      |

Let me know if you want to fetch **other categories** (like fiction, science, etc.) or customize the output further.
'''

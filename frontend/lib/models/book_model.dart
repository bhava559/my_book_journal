class BookModel {
  String bookId;
  String bookName;
  String authorName;
  int totalPages;
  int completedPages;

  BookModel({
    required this.bookId,
    required this.bookName,
    required this.authorName,
    required this.totalPages,
    required this.completedPages,
  });

  factory BookModel.fromJson(Map<String, dynamic> json) {
    int completed = 0;
    if (json['readPage'] != null) {
      List list = json['readPage'];
      if (list.isNotEmpty && list[0]['completedPages'] != null) {
        completed = list[0]['completedPages'];
      }
    }
    return BookModel(
      bookId: json['bookId'] ?? '',
      bookName: json['bookName'] ?? '',
      authorName: json['authorName'] ?? '',
      totalPages: json['totalPages'] ?? 0,
      completedPages: completed,
    );
  }
}

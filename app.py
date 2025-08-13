from flask import Flask, render_template, request, redirect, url_for, jsonify, Response
# from weasyprint import HTML

app = Flask(__name__)

# In-memory data store
books = {
    1: {
        'title': 'My First Book',
        'chapters': {
            1: {'title': 'Chapter 1: Introduction', 'content': 'This is the content of the first chapter.'},
            2: {'title': 'Chapter 2: The Beginning', 'content': 'This is the content of the second chapter.'}
        }
    },
    2: {
        'title': 'Another Book',
        'chapters': {
            1: {'title': 'Chapter 1: A New Start', 'content': 'Content for the new book.'}
        }
    }
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/books')
def list_books():
    return render_template('books.html', books=books)

@app.route('/book/<int:book_id>')
def view_book(book_id):
    book = books.get(book_id)
    if book:
        return render_template('book.html', book=book, book_id=book_id)
    return "Book not found", 404

@app.route('/edit_chapter/<int:book_id>/<int:chapter_id>')
def edit_chapter(book_id, chapter_id):
    book = books.get(book_id)
    if book:
        chapter = book['chapters'].get(chapter_id)
        if chapter:
            return render_template('edit_chapter.html', book_id=book_id, chapter_id=chapter_id, chapter=chapter)
    return "Chapter not found", 404

@app.route('/save_chapter/<int:book_id>/<int:chapter_id>', methods=['POST'])
def save_chapter(book_id, chapter_id):
    book = books.get(book_id)
    if book:
        chapter = book['chapters'].get(chapter_id)
        if chapter:
            chapter['content'] = request.form['content']
            return redirect(url_for('view_book', book_id=book_id))
    return "Chapter not found", 404

@app.route('/api/generate_content', methods=['POST'])
def generate_content():
    prompt = request.json.get('prompt')
    if not prompt:
        return jsonify({'error': 'Prompt is required'}), 400

    # Placeholder for actual AI model call
    generated_content = f"<p>This is AI-generated content based on your idea: '<strong>{prompt}</strong>'.</p>"

    return jsonify({'content': generated_content})

# @app.route('/download_pdf/<int:book_id>')
# def download_pdf(book_id):
#     book = books.get(book_id)
#     if not book:
#         return "Book not found", 404
#
#     html = render_template('pdf_template.html', book=book)
#     pdf = HTML(string=html).write_pdf()
#
#     return Response(pdf,
#                     mimetype='application/pdf',
#                     headers={'Content-Disposition': f'attachment;filename={book["title"]}.pdf'})

if __name__ == '__main__':
    app.run(debug=True)

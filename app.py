from flask import Flask, render_template, request
from data import init_db, add_note, get_notes, delete_note_from_db, update_note_in_db
app =  Flask(__name__)
init_db()
@app.route("/")
def index():
    return render_template("index.html")
@app.route("/notes", methods=["POST"])
def create_note():
    data = request.get_json()
    text = data["text"]
    add_note(text)
    return {"message": "Заметка добавлена"}
@app.route("/notes", methods=["GET"])
def read_notes():
    notes = get_notes()
    return {"notes": notes}
@app.route("/notes/<int:id>", methods=["DELETE"])
def delete_note(id):
    delete_note_from_db(id)
    return {"message": "Заметка удалена"}
@app.route("/notes/<int:id>", methods=["PUT"])
def update_note(id):
    data = request.json
    new_text = data["text"]
    update_note_in_db(id, new_text)
    return {"message": "Заметка добавлена"}
if __name__ == "__main__":
    app.run(debug=True)
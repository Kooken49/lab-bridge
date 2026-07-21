from flask import Flask, request, jsonify
from datetime import datetime
app = Flask(__name__)
notes = {}
next_id = 1

@app.get("/add") # add a note
def add():
    global next_id
    title = request.args.get("title")
    if not title: # VALIDATION
        return jsonify({"error": "title is required"}), 400
    note = {"id": next_id, "title": title,
        "body": request.args.get("body", ""),
        "created_at": datetime.now().isoformat()}
    notes[next_id] = note
    next_id += 1
    return jsonify(note), 201

@app.get("/notes") # list all notes
def list_all():
    return jsonify(list(notes.values()))

@app.get("/notes/<int:nid>") # get one note
def get_one(nid):
    if nid not in notes:
        return jsonify({"error": "note not found"}), 404
    return jsonify(notes[nid])
    
app.run(port=5050)
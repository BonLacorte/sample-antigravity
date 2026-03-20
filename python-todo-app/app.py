import os
from flask import Flask, jsonify, request, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Configure SQLite database
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'todo.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Todo(db.Model):
    """
    Todo model representing a single task in the database.
    """
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    completed = db.Column(db.Boolean, default=False)

    def to_dict(self):
        """
        Convert the Todo object to a dictionary for JSON serialization.
        """
        return {
            'id': self.id,
            'title': self.title,
            'completed': self.completed
        }

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    """
    Serve the main frontend application (index.html).
    """
    return render_template('index.html')

@app.route('/api/todos', methods=['GET'])
def get_todos():
    """
    Retrieve all todo items from the database and return them as JSON.
    """
    todos = Todo.query.all()
    return jsonify([todo.to_dict() for todo in todos])

@app.route('/api/todos', methods=['POST'])
def add_todo():
    """
    Create a new todo item based on the JSON payload.
    """
    data = request.get_json()
    if not data or not data.get('title'):
        return jsonify({'error': 'Title is required'}), 400
    
    new_todo = Todo(title=data['title'])
    db.session.add(new_todo)
    db.session.commit()
    
    return jsonify(new_todo.to_dict()), 201

@app.route('/api/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    """
    Update the completed status or title of an existing todo.
    """
    todo = db.session.get(Todo, todo_id)
    if not todo:
        return jsonify({'error': 'Todo not found'}), 404
        
    data = request.get_json()
    if 'completed' in data:
        todo.completed = data['completed']
    if 'title' in data:
        todo.title = data['title']
        
    db.session.commit()
    return jsonify(todo.to_dict())

@app.route('/api/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    """
    Delete a specific todo item by its ID.
    """
    todo = db.session.get(Todo, todo_id)
    if not todo:
        return jsonify({'error': 'Todo not found'}), 404
        
    db.session.delete(todo)
    db.session.commit()
    return jsonify({'success': True}), 200

if __name__ == '__main__':
    app.run(debug=True, port=5001)

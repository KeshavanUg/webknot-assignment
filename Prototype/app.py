
import sqlite3
from flask import Flask, request, jsonify, g
from datetime import datetime

app = Flask(__name__)
DATABASE = 'database.db'


def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(DATABASE, check_same_thread=False)
        g.db.row_factory = sqlite3.Row
    return g.db

@app.teardown_appcontext
def close_db(error):
    db = g.pop('db', None)
    if db is not None:
        db.close()

def init_db():
    conn = sqlite3.connect(DATABASE, check_same_thread=False)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS Colleges (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL
    )''')
    # Students
    c.execute('''CREATE TABLE IF NOT EXISTS Students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        college_id INTEGER,
        FOREIGN KEY(college_id) REFERENCES Colleges(id)
    )''')
    # Events
    c.execute('''CREATE TABLE IF NOT EXISTS Events (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        type TEXT NOT NULL,
        date TEXT NOT NULL,
        college_id INTEGER,
        FOREIGN KEY(college_id) REFERENCES Colleges(id)
    )''')
    # Registrations
    c.execute('''CREATE TABLE IF NOT EXISTS Registrations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        event_id INTEGER,
        registered_at TEXT,
        UNIQUE(student_id, event_id),
        FOREIGN KEY(student_id) REFERENCES Students(id),
        FOREIGN KEY(event_id) REFERENCES Events(id)
    )''')
    # Attendance
    c.execute('''CREATE TABLE IF NOT EXISTS Attendance (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        event_id INTEGER,
        attended_at TEXT,
        UNIQUE(student_id, event_id),
        FOREIGN KEY(student_id) REFERENCES Students(id),
        FOREIGN KEY(event_id) REFERENCES Events(id)
    )''')
    # Feedback
    c.execute('''CREATE TABLE IF NOT EXISTS Feedback (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        event_id INTEGER,
        rating INTEGER,
        comment TEXT,
        submitted_at TEXT,
        UNIQUE(student_id, event_id),
        FOREIGN KEY(student_id) REFERENCES Students(id),
        FOREIGN KEY(event_id) REFERENCES Events(id)
    )''')
    conn.commit()
    conn.close()


# Ensure DB is initialized only once
db_initialized = False

@app.before_request
def setup():
    global db_initialized
    if not db_initialized:
        init_db()
        db_initialized = True

@app.route('/colleges', methods=['POST'])
def create_college():
    data = request.json
    conn = get_db()
    c = conn.cursor()
    c.execute('INSERT INTO Colleges (name) VALUES (?)', (data['name'],))
    conn.commit()
    return jsonify({'message': 'College created'}), 201

@app.route('/students', methods=['POST'])
def create_student():
    data = request.json
    conn = get_db()
    c = conn.cursor()
    c.execute('INSERT INTO Students (name, email, college_id) VALUES (?, ?, ?)',
              (data['name'], data['email'], data['college_id']))
    conn.commit()
    return jsonify({'message': 'Student created'}), 201

@app.route('/events', methods=['POST'])
def create_event():
    data = request.json
    conn = get_db()
    c = conn.cursor()
    c.execute('INSERT INTO Events (name, type, date, college_id) VALUES (?, ?, ?, ?)',
              (data['name'], data['type'], data['date'], data['college_id']))
    conn.commit()
    return jsonify({'message': 'Event created'}), 201

@app.route('/register', methods=['POST'])
def register_student():
    data = request.json
    conn = get_db()
    c = conn.cursor()
    try:
        c.execute('INSERT INTO Registrations (student_id, event_id, registered_at) VALUES (?, ?, ?)',
                  (data['student_id'], data['event_id'], datetime.now().isoformat()))
        conn.commit()
        return jsonify({'message': 'Student registered for event'}), 201
    except sqlite3.IntegrityError:
        return jsonify({'error': 'Already registered'}), 400

@app.route('/attendance', methods=['POST'])
def mark_attendance():
    data = request.json
    conn = get_db()
    c = conn.cursor()
    try:
        c.execute('INSERT INTO Attendance (student_id, event_id, attended_at) VALUES (?, ?, ?)',
                  (data['student_id'], data['event_id'], datetime.now().isoformat()))
        conn.commit()
        return jsonify({'message': 'Attendance marked'}), 201
    except sqlite3.IntegrityError:
        return jsonify({'error': 'Attendance already marked'}), 400

@app.route('/feedback', methods=['POST'])
def submit_feedback():
    data = request.json
    conn = get_db()
    c = conn.cursor()
    try:
        c.execute('INSERT INTO Feedback (student_id, event_id, rating, comment, submitted_at) VALUES (?, ?, ?, ?, ?)',
                  (data['student_id'], data['event_id'], data['rating'], data.get('comment', ''), datetime.now().isoformat()))
        conn.commit()
        return jsonify({'message': 'Feedback submitted'}), 201
    except sqlite3.IntegrityError:
        return jsonify({'error': 'Feedback already submitted'}), 400

@app.route('/reports/registrations', methods=['GET'])
def registrations_report():
    conn = get_db()
    c = conn.cursor()
    c.execute('''SELECT Events.name, COUNT(Registrations.id) as total_registrations
                 FROM Events LEFT JOIN Registrations ON Events.id = Registrations.event_id
                 GROUP BY Events.id ORDER BY total_registrations DESC''')
    result = [dict(row) for row in c.fetchall()]
    return jsonify(result)

@app.route('/reports/attendance', methods=['GET'])
def attendance_report():
    conn = get_db()
    c = conn.cursor()
    c.execute('''SELECT Events.name, 
                        COUNT(Attendance.id) * 100.0 / (SELECT COUNT(*) FROM Registrations WHERE event_id = Events.id) as attendance_percentage
                 FROM Events LEFT JOIN Attendance ON Events.id = Attendance.event_id
                 GROUP BY Events.id''')
    result = [dict(row) for row in c.fetchall()]
    return jsonify(result)

@app.route('/reports/feedback', methods=['GET'])
def feedback_report():
    conn = get_db()
    c = conn.cursor()
    c.execute('''SELECT Events.name, AVG(Feedback.rating) as avg_rating
                 FROM Events LEFT JOIN Feedback ON Events.id = Feedback.event_id
                 GROUP BY Events.id''')
    result = [dict(row) for row in c.fetchall()]
    return jsonify(result)

@app.route('/reports/popularity', methods=['GET'])
def popularity_report():
    conn = get_db()
    c = conn.cursor()
    c.execute('''SELECT Events.name, COUNT(Registrations.id) as registrations
                 FROM Events LEFT JOIN Registrations ON Events.id = Registrations.event_id
                 GROUP BY Events.id ORDER BY registrations DESC''')
    result = [dict(row) for row in c.fetchall()]
    return jsonify(result)

@app.route('/reports/participation', methods=['GET'])
def participation_report():
    conn = get_db()
    c = conn.cursor()
    c.execute('''SELECT Students.name, COUNT(Attendance.id) as events_attended
                 FROM Students LEFT JOIN Attendance ON Students.id = Attendance.student_id
                 GROUP BY Students.id ORDER BY events_attended DESC''')
    result = [dict(row) for row in c.fetchall()]
    return jsonify(result)

@app.route('/reports/top3', methods=['GET'])
def top3_students():
    conn = get_db()
    c = conn.cursor()
    c.execute('''SELECT Students.name, COUNT(Attendance.id) as events_attended
                 FROM Students LEFT JOIN Attendance ON Students.id = Attendance.student_id
                 GROUP BY Students.id ORDER BY events_attended DESC LIMIT 3''')
    result = [dict(row) for row in c.fetchall()]
    return jsonify(result)

@app.route('/reports/filter', methods=['GET'])
def filter_report():
    event_type = request.args.get('type')
    conn = get_db()
    c = conn.cursor()
    c.execute('''SELECT Events.name, Events.type, COUNT(Registrations.id) as registrations
                 FROM Events LEFT JOIN Registrations ON Events.id = Registrations.event_id
                 WHERE Events.type = ?
                 GROUP BY Events.id ORDER BY registrations DESC''', (event_type,))
    result = [dict(row) for row in c.fetchall()]
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)

from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(250), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # 'teacher' or 'student'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    teacher_profile = db.relationship('Teacher', backref='user', uselist=False, cascade="all, delete-orphan")
    student_profile = db.relationship('Student', backref='user', uselist=False, cascade="all, delete-orphan")

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Teacher(db.Model):
    __tablename__ = 'teachers'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    department = db.Column(db.String(100))
    phone = db.Column(db.String(20))

    # Relationships
    students_created = db.relationship('Student', backref='creator', lazy=True)
    notes_uploaded = db.relationship('Note', backref='uploader', lazy=True)

class Student(db.Model):
    __tablename__ = 'students'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    roll_number = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(120))
    department = db.Column(db.String(100))
    semester = db.Column(db.Integer, default=1)
    phone = db.Column(db.String(20))
    photo_path = db.Column(db.String(255))
    created_by = db.Column(db.Integer, db.ForeignKey('teachers.id'))

    # Relationships
    marks = db.relationship('Mark', backref='student', cascade="all, delete-orphan", lazy=True)
    arrears = db.relationship('Arrear', backref='student', cascade="all, delete-orphan", lazy=True)

class Subject(db.Model):
    __tablename__ = 'subjects'
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(20), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    department = db.Column(db.String(100))
    semester = db.Column(db.Integer, default=1)

    # Relationships
    marks = db.relationship('Mark', backref='subject', cascade="all, delete-orphan", lazy=True)
    arrears = db.relationship('Arrear', backref='subject', cascade="all, delete-orphan", lazy=True)
    notes = db.relationship('Note', backref='subject', cascade="all, delete-orphan", lazy=True)

class Mark(db.Model):
    __tablename__ = 'marks'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id', ondelete='CASCADE'), nullable=False)
    subject_id = db.Column(db.Integer, db.ForeignKey('subjects.id', ondelete='CASCADE'), nullable=False)
    marks_obtained = db.Column(db.Integer, nullable=False)
    max_marks = db.Column(db.Integer, default=100)
    exam_type = db.Column(db.String(50), nullable=False)  # 'Internal', 'Semester'

class Arrear(db.Model):
    __tablename__ = 'arrears'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id', ondelete='CASCADE'), nullable=False)
    subject_id = db.Column(db.Integer, db.ForeignKey('subjects.id', ondelete='CASCADE'), nullable=False)
    status = db.Column(db.String(20), default='Active')  # 'Active' or 'Cleared'
    exam_month_year = db.Column(db.String(50))  # e.g., 'Nov 2025'

class Note(db.Model):
    __tablename__ = 'notes'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    file_path = db.Column(db.String(255), nullable=False)
    subject_id = db.Column(db.Integer, db.ForeignKey('subjects.id', ondelete='CASCADE'), nullable=False)
    uploaded_by = db.Column(db.Integer, db.ForeignKey('teachers.id', ondelete='CASCADE'), nullable=False)
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)

class ChatbotQuestion(db.Model):
    __tablename__ = 'chatbot_questions'
    id = db.Column(db.Integer, primary_key=True)
    question_pattern = db.Column(db.String(255), nullable=False)
    category = db.Column(db.String(50), nullable=False)  # 'courses', 'fees', 'admissions', 'hostel', 'timings', 'contact'

    responses = db.relationship('ChatbotResponse', backref='question', cascade="all, delete-orphan", lazy=True)

class ChatbotResponse(db.Model):
    __tablename__ = 'chatbot_responses'
    id = db.Column(db.Integer, primary_key=True)
    question_id = db.Column(db.Integer, db.ForeignKey('chatbot_questions.id', ondelete='CASCADE'), nullable=False)
    response_text = db.Column(db.Text, nullable=False)

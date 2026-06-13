from flask import Flask
from models import db, Subject, ChatbotQuestion, ChatbotResponse
import os

def create_app():
    app = Flask(__name__)
    base_dir = os.path.abspath(os.path.dirname(__file__))
    db_path = os.path.join(base_dir, 'instance', 'chatbot.db')
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    db.init_app(app)
    return app

def seed_database():
    app = create_app()
    with app.app_context():
        # Create all tables
        db.create_all()
        print("Database tables created successfully!")

        # 1. Seed Subjects
        if Subject.query.count() == 0:
            default_subjects = [
                # BA Tamil
                Subject(code='TAM101', name='Tamil Literature I', department='BA Tamil', semester=1),
                Subject(code='TAM102', name='Grammar & History I', department='BA Tamil', semester=1),
                Subject(code='TAM201', name='Tamil Literature II', department='BA Tamil', semester=2),
                # BA English
                Subject(code='ENG101', name='English Literature I', department='BA English', semester=1),
                Subject(code='ENG102', name='Prose & Poetry', department='BA English', semester=1),
                Subject(code='ENG201', name='English Literature II', department='BA English', semester=2),
                # BCA
                Subject(code='BCA101', name='Introduction to Programming', department='BCA', semester=1),
                Subject(code='BCA102', name='Digital Principles', department='BCA', semester=1),
                Subject(code='BCA201', name='Data Structures', department='BCA', semester=2),
                # BSc Computer Science
                Subject(code='CSC101', name='Programming in C', department='BSc Computer Science', semester=1),
                Subject(code='CSC102', name='Computer Organisation', department='BSc Computer Science', semester=1),
                Subject(code='CSC201', name='Object Oriented Programming', department='BSc Computer Science', semester=2),
                # BSc Physics
                Subject(code='PHY101', name='Mechanics & Properties of Matter', department='BSc Physics', semester=1),
                Subject(code='PHY102', name='Thermal Physics', department='BSc Physics', semester=1),
                Subject(code='PHY201', name='Optics & Spectroscopy', department='BSc Physics', semester=2),
                # BSc Chemistry
                Subject(code='CHE101', name='General Chemistry I', department='BSc Chemistry', semester=1),
                Subject(code='CHE102', name='Organic Chemistry I', department='BSc Chemistry', semester=1),
                Subject(code='CHE201', name='Inorganic Chemistry I', department='BSc Chemistry', semester=2),
                # BBA
                Subject(code='BBA101', name='Principles of Management', department='BBA', semester=1),
                Subject(code='BBA102', name='Business Communication', department='BBA', semester=1),
                Subject(code='BBA201', name='Organizational Behaviour', department='BBA', semester=2),
                # BCom
                Subject(code='BCM101', name='Financial Accounting I', department='BCom', semester=1),
                Subject(code='BCM102', name='Business Organisation', department='BCom', semester=1),
                Subject(code='BCM201', name='Financial Accounting II', department='BCom', semester=2),
            ]
            db.session.bulk_save_objects(default_subjects)
            db.session.commit()
            print("Seeded default subjects.")
        else:
            print("Subjects already exist, skipping seeding.")

        # 2. Seed FAQ Chatbot Questions & Responses
        if ChatbotQuestion.query.count() == 0:
            faq_data = [
                {
                    'pattern': 'courses,degree,departments,what subjects do you offer,programs,majors',
                    'category': 'courses',
                    'response': 'We offer Undergraduate programs in BA Tamil, BA English, BCA, BSc Computer Science, BSc Physics, BSc Chemistry, BBA, and BCom.'
                },
                {
                    'pattern': 'fee,cost,price,tuition,payment,expensive',
                    'category': 'fees',
                    'response': 'The tuition fee structure varies by course: BA Tamil/English is $1,200/semester, BCom/BBA/BCA is $1,800/semester, and BSc Computer Science/Physics/Chemistry is $2,000/semester. Hostel and library fees are billed separately.'
                },
                {
                    'pattern': 'admission,apply,how to join,enroll,registration,requirements',
                    'category': 'admissions',
                    'response': 'Admissions are open for the upcoming academic year! You can apply online via our admissions portal or visit the campus admin office. Minimum eligibility is 60% in high school board exams.'
                },
                {
                    'pattern': 'hostel,accommodation,dorm,housing,mess,food,living',
                    'category': 'hostel',
                    'response': 'Yes, we provide separate hostel facilities for boys and girls. Rooms are available in single, double, and triple sharing. Amenities include Wi-Fi, laundry, common rooms, and 24/7 security. Hostel fee is $800/semester including food.'
                },
                {
                    'pattern': 'time,timings,hours,schedule,working days,days open',
                    'category': 'timings',
                    'response': 'The college operates from Monday to Friday, 9:00 AM to 4:00 PM. The library is open from 8:00 AM to 8:00 PM, and labs are open during class hours.'
                },
                {
                    'pattern': 'contact,phone,email,address,location,where,phone number',
                    'category': 'contact',
                    'response': 'Our campus is located at 123 College Avenue, University District. You can reach us at +1 (555) 123-4567 or email us at contact@edupulse.edu.'
                }
            ]

            for item in faq_data:
                q = ChatbotQuestion(question_pattern=item['pattern'], category=item['category'])
                db.session.add(q)
                db.session.flush() # gets the ID of q
                
                r = ChatbotResponse(question_id=q.id, response_text=item['response'])
                db.session.add(r)
            
            db.session.commit()
            print("Seeded FAQ chatbot data.")
        else:
            print("Chatbot questions already exist, skipping seeding.")

if __name__ == '__main__':
    seed_database()

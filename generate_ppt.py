import sys
import subprocess

# Auto-install python-pptx if it is not installed
try:
    import pptx
except ImportError:
    print("Installing python-pptx package...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "python-pptx"])
    import pptx

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

def create_presentation():
    prs = Presentation()
    
    # Set slide dimensions to 16:9 Widescreen
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    # Custom Theme Colors (Dark Slate & Emerald Green)
    COLOR_BG = RGBColor(15, 23, 42)        # Slate Dark BG
    COLOR_CARD = RGBColor(30, 41, 59)      # Slightly lighter card BG
    COLOR_WHITE = RGBColor(255, 255, 255)  # White text
    COLOR_GREEN = RGBColor(16, 185, 129)   # Emerald Green
    COLOR_MUTED = RGBColor(148, 163, 184)  # Muted grey text

    def set_dark_background(slide):
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = COLOR_BG

    def add_slide_header(slide, title_text):
        # Header text box
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(11.733), Inches(0.8))
        tf = title_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.size = Pt(36)
        p.font.bold = True
        p.font.color.rgb = COLOR_GREEN
        p.font.name = 'Outfit'

    # Slide 1: Title Slide (Custom Layout)
    slide_layout = prs.slide_layouts[6] # Blank layout
    slide = prs.slides.add_slide(slide_layout)
    set_dark_background(slide)
    
    # Decorative card background
    card = slide.shapes.add_shape(
        1, # Rectangle
        Inches(1.5), Inches(1.5), Inches(10.333), Inches(4.5)
    )
    card.fill.solid()
    card.fill.fore_color.rgb = COLOR_CARD
    card.line.color.rgb = COLOR_GREEN
    card.line.width = Pt(2)
    
    # Title & Subtitle text inside card
    title_box = slide.shapes.add_textbox(Inches(2.0), Inches(2.2), Inches(9.333), Inches(3.0))
    tf = title_box.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "EDUPULSE MANAGEMENT SYSTEM"
    p.alignment = PP_ALIGN.CENTER
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = COLOR_GREEN
    p.font.name = 'Outfit'
    
    p2 = tf.add_paragraph()
    p2.text = "Unified College Portal with Integrated SQLite AI Chatbot"
    p2.alignment = PP_ALIGN.CENTER
    p2.font.size = Pt(22)
    p2.font.color.rgb = COLOR_WHITE
    p2.font.name = 'Inter'
    
    p3 = tf.add_paragraph()
    p3.text = "\nAcademic Management, Subject Control, and Multi-Portal Authentication"
    p3.alignment = PP_ALIGN.CENTER
    p3.font.size = Pt(14)
    p3.font.color.rgb = COLOR_MUTED
    p3.font.name = 'Inter'

    # Slide 2: Project Overview
    slide = prs.slides.add_slide(slide_layout)
    set_dark_background(slide)
    add_slide_header(slide, "Project Overview")
    
    content_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0))
    tf = content_box.text_frame
    tf.word_wrap = True
    
    bullets = [
        ("Unified Portal", "A consolidated web application bridging students, teachers, and curriculum mapping."),
        ("Modern & Premium Aesthetics", "Implemented dark glassmorphism styling, clean custom slide-up login animations, and responsive components."),
        ("Dynamic Academic Analytics", "Interactive statistics tracking student performance, semester enrollment distributions, and pass/fail rates."),
        ("Database-Integrated AI Chatbot", "A smart query assistant that reads real-time database state (e.g. counting student registries, active arrears) and maps FAQ rules dynamically.")
    ]
    
    for i, (title, desc) in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(14)
        run_bold = p.add_run()
        run_bold.text = f"•  {title}: "
        run_bold.font.bold = True
        run_bold.font.size = Pt(20)
        run_bold.font.color.rgb = COLOR_GREEN
        run_bold.font.name = 'Inter'
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.size = Pt(20)
        run_desc.font.color.rgb = COLOR_WHITE
        run_desc.font.name = 'Inter'

    # Slide 3: Student Portal Features
    slide = prs.slides.add_slide(slide_layout)
    set_dark_background(slide)
    add_slide_header(slide, "Student Portal Features")
    
    content_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0))
    tf = content_box.text_frame
    tf.word_wrap = True
    
    bullets = [
        ("Dashboard Landing", "Immediate visualization of enrolled semester, department registry, and profile picture upload."),
        ("Academic Grade Book", "Instant query access to marks categorized by Internals and Semester final exams."),
        ("Backlogs & Arrears Tracker", "Clear transparent interface tracking uncleared backlogs and exam sessions."),
        ("Lecture Material Library", "Download study notes directly, sorted by code and mapped by classroom teachers."),
        ("Chatbot Assistance", "A float-triggered virtual guide to answer college FAQs, tuition structures, and schedules.")
    ]
    
    for i, (title, desc) in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(14)
        run_bold = p.add_run()
        run_bold.text = f"•  {title}: "
        run_bold.font.bold = True
        run_bold.font.size = Pt(20)
        run_bold.font.color.rgb = COLOR_GREEN
        run_bold.font.name = 'Inter'
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.size = Pt(20)
        run_desc.font.color.rgb = COLOR_WHITE
        run_desc.font.name = 'Inter'

    # Slide 4: Teacher Portal Features
    slide = prs.slides.add_slide(slide_layout)
    set_dark_background(slide)
    add_slide_header(slide, "Teacher Portal Features")
    
    content_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0))
    tf = content_box.text_frame
    tf.word_wrap = True
    
    bullets = [
        ("Student Registry Control (CRUD)", "Register student login user profiles, upload photos, edit records, and reset passwords."),
        ("Subject Curriculum Editor (CRUD)", "New addition to add, edit, or delete subject codes and names with DB cascades."),
        ("Academic Performance Entry", "Post internal and final grades directly, automatically updating student views."),
        ("Note Repository Uplink", "Upload notes files (PDFs, presentations) instantly mapped to courses."),
        ("AI Training Panel", "Train the chatbot dynamically by adding pattern matching keywords and responses.")
    ]
    
    for i, (title, desc) in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(14)
        run_bold = p.add_run()
        run_bold.text = f"•  {title}: "
        run_bold.font.bold = True
        run_bold.font.size = Pt(20)
        run_bold.font.color.rgb = COLOR_GREEN
        run_bold.font.name = 'Inter'
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.size = Pt(20)
        run_desc.font.color.rgb = COLOR_WHITE
        run_desc.font.name = 'Inter'

    # Slide 5: Tech Stack & System Architecture
    slide = prs.slides.add_slide(slide_layout)
    set_dark_background(slide)
    add_slide_header(slide, "Tech Stack & Architecture")
    
    content_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0))
    tf = content_box.text_frame
    tf.word_wrap = True
    
    bullets = [
        ("Backend Framework", "Flask (Python) - Lightweight, modular, utilizing blueprint routes for clean concerns separation."),
        ("Database Engine", "SQLite - Embedded, local file database providing serverless, zero-configuration data structures."),
        ("ORM Layer", "Flask-SQLAlchemy - Maps Python models to database tables and handles cascade relationships."),
        ("Frontend Style", "HTML5, CSS3 with glassmorphism overlays, custom keyframe animations, and Bootstrap 5 layout grids."),
        ("Visual Analytics", "Chart.js - Client-side library rendering dynamic bar and pie charts of grades and semester counts.")
    ]
    
    for i, (title, desc) in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(14)
        run_bold = p.add_run()
        run_bold.text = f"•  {title}: "
        run_bold.font.bold = True
        run_bold.font.size = Pt(20)
        run_bold.font.color.rgb = COLOR_GREEN
        run_bold.font.name = 'Inter'
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.size = Pt(20)
        run_desc.font.color.rgb = COLOR_WHITE
        run_desc.font.name = 'Inter'

    # Slide 6: Database Models Schema
    slide = prs.slides.add_slide(slide_layout)
    set_dark_background(slide)
    add_slide_header(slide, "Database Models & Relational Schema")
    
    content_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0))
    tf = content_box.text_frame
    tf.word_wrap = True
    
    bullets = [
        ("User model", "ID, username, password_hash, and role (student / teacher). Base login credentials."),
        ("Teacher & Student profile models", "Linked 1-to-1 with User. Holds names, contact info, departments, and semesters."),
        ("Subject model", "ID, code, name, department, semester. Subject configurations globally mapped."),
        ("Mark & Arrear models", "Linked with Subject and Student. Marks score values; Arrears handle backlogs."),
        ("Note model", "Links title, document file path, subject ID, and teacher ID to manage class downloads."),
        ("ChatbotQuestion & ChatbotResponse", "Relational tables for keywords pattern-matching rules and answer templates.")
    ]
    
    for i, (title, desc) in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(14)
        run_bold = p.add_run()
        run_bold.text = f"•  {title}: "
        run_bold.font.bold = True
        run_bold.font.size = Pt(18)
        run_bold.font.color.rgb = COLOR_GREEN
        run_bold.font.name = 'Inter'
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.size = Pt(18)
        run_desc.font.color.rgb = COLOR_WHITE
        run_desc.font.name = 'Inter'

    # Slide 7: Recent Key Enhancements
    slide = prs.slides.add_slide(slide_layout)
    set_dark_background(slide)
    add_slide_header(slide, "Recent Key Enhancements")
    
    content_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0))
    tf = content_box.text_frame
    tf.word_wrap = True
    
    bullets = [
        ("Flexible Authentication", "Teachers can now log in using either their User Name OR registered Gmail ID / Email address."),
        ("Forgot Password Reset Flow", "A secure verification page requiring username/email details matching the DB to reset the password."),
        ("Direct Subject Editing", "Added dedicated curriculum edit pane for teachers to modify subject codes and names dynamically."),
        ("Interactive Form Polish", "Upgraded form inputs to implement modern CSS float labels that animate on focus.")
    ]
    
    for i, (title, desc) in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(14)
        run_bold = p.add_run()
        run_bold.text = f"•  {title}: "
        run_bold.font.bold = True
        run_bold.font.size = Pt(20)
        run_bold.font.color.rgb = COLOR_GREEN
        run_bold.font.name = 'Inter'
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.size = Pt(20)
        run_desc.font.color.rgb = COLOR_WHITE
        run_desc.font.name = 'Inter'

    # Slide 8: Future Scope
    slide = prs.slides.add_slide(slide_layout)
    set_dark_background(slide)
    add_slide_header(slide, "Conclusion & Future Work")
    
    content_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0))
    tf = content_box.text_frame
    tf.word_wrap = True
    
    bullets = [
        ("Automated Alerts Integration", "Implement SMTP email service to auto-notify students when grades or arrears are posted."),
        ("NLP Chatbot Upgrade", "Enhance query handling using Natural Language Processing (NLP) models instead of substring keyword patterns."),
        ("Online Examinations", "Build an automated testing platform enabling students to take quizzes and get graded instantly."),
        ("Modular Design", "The clean division of blueprints allows seamless deployment of scheduling, billing, or event portals.")
    ]
    
    for i, (title, desc) in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(14)
        run_bold = p.add_run()
        run_bold.text = f"•  {title}: "
        run_bold.font.bold = True
        run_bold.font.size = Pt(20)
        run_bold.font.color.rgb = COLOR_GREEN
        run_bold.font.name = 'Inter'
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.size = Pt(20)
        run_desc.font.color.rgb = COLOR_WHITE
        run_desc.font.name = 'Inter'

    prs.save("EduPulse_Presentation.pptx")
    print("Presentation saved successfully to 'EduPulse_Presentation.pptx'")

if __name__ == '__main__':
    create_presentation()

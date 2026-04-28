from fpdf import FPDF

class CV(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 16)
        self.cell(0, 10, 'ALDREI LOUIS DM. RAMOS', 0, 1, 'C')
        self.set_font('Arial', '', 11)
        self.cell(0, 6, 'IT Student | Cybersecurity Enthusiast', 0, 1, 'C')
        self.set_font('Arial', '', 10)
        self.cell(0, 6, 'Email: ramosaldreilouis@gmail.com  |  Phone: +63 927 114 9788', 0, 1, 'C')
        self.cell(0, 6, 'GitHub: github.com/ramosaldreilouis-create  |  Facebook: facebook.com/aldreilouis.ramos', 0, 1, 'C')
        self.ln(4)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(4)

pdf = CV()
pdf.add_page()
pdf.set_auto_page_break(auto=True, margin=15)

# EDUCATION
pdf.set_font('Arial', 'B', 13)
pdf.cell(0, 10, 'EDUCATION', 0, 1)
pdf.set_font('Arial', 'B', 11)
pdf.cell(0, 8, 'PHINMA ARAULLO UNIVERSITY', 0, 1)
pdf.set_font('Arial', '', 11)
pdf.cell(0, 6, 'Bachelor of Science in Information Technology  |  2025 - Present', 0, 1)
pdf.ln(2)
pdf.set_font('Arial', 'B', 11)
pdf.cell(0, 8, 'Alejandro E. Judan National High School', 0, 1)
pdf.set_font('Arial', '', 11)
pdf.cell(0, 6, 'Humanities and Social Sciences  |  2024 - 2025', 0, 1)
pdf.ln(6)

# SKILLS
pdf.set_font('Arial', 'B', 13)
pdf.cell(0, 10, 'SKILLS', 0, 1)
pdf.set_font('Arial', '', 11)
pdf.cell(0, 6, '* HTML (75%)    * CSS (69%)    * JavaScript (56%)    * Python (78%)    * Java (83%)', 0, 1)
pdf.cell(0, 6, '* UI/UX Design (75%)    * Problem Solving (93%)', 0, 1)
pdf.ln(6)

# PROFILE / BACKGROUND
pdf.set_font('Arial', 'B', 13)
pdf.cell(0, 10, 'PROFILE', 0, 1)
pdf.set_font('Arial', '', 11)
pdf.multi_cell(0, 6, 'Information Technology student with a strong interest in building modern, functional, and user-focused digital solutions. Experienced in front-end technologies including HTML, CSS, and JavaScript. Continuously expanding knowledge in backend development and database systems. Focused on web development and interface design with attention to user experience. Passionate about cybersecurity, ethical hacking, threat analysis, and vulnerability assessment.')
pdf.ln(6)

# PROJECTS
pdf.set_font('Arial', 'B', 13)
pdf.cell(0, 10, 'PROJECTS', 0, 1)

projects = [
    ('Art Exhibit Website', 'HTML/CSS, UI Design', 'A visually engaging website designed to showcase various artworks in a structured and interactive online gallery. Highlights artist information, artwork details, and exhibition themes.'),
    ('Attendance Tracer', 'Python, Database', 'A simple yet functional system designed to record and manage student attendance efficiently. Allows users to track daily attendance, view records, and ensure organized data management.'),
    ('Portfolio Website', 'Modern Web, Cybersecurity', 'A personal website that serves as a digital profile showcasing skills, projects, and background information. Designed with modern UI, responsive layout, and organized content sections.')
]

for title, tags, desc in projects:
    pdf.set_font('Arial', 'B', 11)
    pdf.cell(0, 8, title, 0, 1)
    pdf.set_font('Arial', 'I', 10)
    pdf.cell(0, 6, tags, 0, 1)
    pdf.set_font('Arial', '', 11)
    pdf.multi_cell(0, 6, desc)
    pdf.ln(2)

pdf.ln(2)

# INTERESTS
pdf.set_font('Arial', 'B', 13)
pdf.cell(0, 10, 'INTERESTS', 0, 1)
pdf.set_font('Arial', '', 11)
pdf.multi_cell(0, 6, 'Exploring how technology shapes modern life and creating practical and innovative solutions. Interested in web development, designing clean and responsive user interfaces, learning new programming languages, experimenting with modern frameworks, and understanding how systems work behind the scenes. Engaging in problem-solving and logical thinking through coding challenges.')

pdf.output('cv.pdf')
print('cv.pdf created successfully')


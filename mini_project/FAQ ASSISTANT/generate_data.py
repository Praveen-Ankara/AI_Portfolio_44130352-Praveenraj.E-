import pandas as pd

# Sample college FAQ data
faqs = [
    {
        "faq_id": "FAQ001",
        "category": "Admissions",
        "question": "How can I apply for admission?",
        "answer": "Students can apply for admission through the college admission portal.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ002",
        "category": "Admissions",
        "question": "What documents are required for admission?",
        "answer": "Students need their academic certificates, transfer certificate, identity proof and photographs.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ003",
        "category": "Admissions",
        "question": "Can I apply for admission online?",
        "answer": "Yes, students can submit their admission applications through the online portal.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ004",
        "category": "Admissions",
        "question": "Is there an entrance examination?",
        "answer": "Entrance examination requirements depend on the selected course.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ005",
        "category": "Admissions",
        "question": "How can I check my admission status?",
        "answer": "Students can check their admission status through the college admission portal.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ006",
        "category": "Fees",
        "question": "How can I pay my college fees?",
        "answer": "Students can pay fees through the approved online payment portal or college accounts office.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ007",
        "category": "Fees",
        "question": "Can I pay fees in installments?",
        "answer": "Installment payment options are subject to college approval.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ008",
        "category": "Fees",
        "question": "Where can I get my fee receipt?",
        "answer": "Fee receipts can be downloaded from the student portal after successful payment.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ009",
        "category": "Fees",
        "question": "What should I do if my online fee payment fails?",
        "answer": "Contact the accounts office with your transaction details if payment fails.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ010",
        "category": "Fees",
        "question": "Are scholarships available?",
        "answer": "Scholarship information is available through the college scholarship office.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ011",
        "category": "Hostel",
        "question": "How can I apply for hostel accommodation?",
        "answer": "Students can apply for hostel accommodation through the hostel administration office.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ012",
        "category": "Hostel",
        "question": "Are separate hostels available for boys and girls?",
        "answer": "Hostel accommodation arrangements are managed according to college policies.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ013",
        "category": "Hostel",
        "question": "Is food provided in the hostel?",
        "answer": "Hostel dining facilities are available according to the institution's arrangements.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ014",
        "category": "Hostel",
        "question": "Whom should I contact for hostel complaints?",
        "answer": "Students can contact the hostel warden for accommodation-related complaints.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ015",
        "category": "Hostel",
        "question": "Can visitors enter the hostel?",
        "answer": "Visitors must follow the hostel visitor rules and obtain required permission.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ016",
        "category": "Exams",
        "question": "Where can I find the examination timetable?",
        "answer": "The examination timetable is published on the student portal.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ017",
        "category": "Exams",
        "question": "How can I download my hall ticket?",
        "answer": "Students can download their hall tickets through the examination portal.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ018",
        "category": "Exams",
        "question": "What happens if I miss an examination?",
        "answer": "Students should contact the examination office to understand the applicable rules.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ019",
        "category": "Exams",
        "question": "How can I check my examination results?",
        "answer": "Examination results are published through the student results portal.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ020",
        "category": "Exams",
        "question": "How can I apply for revaluation?",
        "answer": "Students can apply for revaluation through the examination office within the announced period.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ021",
        "category": "Library",
        "question": "What are the library opening hours?",
        "answer": "Students can check the library notice board or student portal for current opening hours.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ022",
        "category": "Library",
        "question": "How can I borrow books from the library?",
        "answer": "Students can borrow books using their valid college library identity card.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ023",
        "category": "Library",
        "question": "Can I renew a borrowed book?",
        "answer": "Book renewal is subject to library rules and availability.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ024",
        "category": "Library",
        "question": "What happens if I lose a library book?",
        "answer": "Students should report lost books to the librarian and follow the replacement policy.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ025",
        "category": "Library",
        "question": "Can I access digital learning resources?",
        "answer": "Digital learning resources may be available through the college library portal.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ026",
        "category": "Transport",
        "question": "Does the college provide bus facilities?",
        "answer": "Students can contact the transport office for information about available bus facilities.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ027",
        "category": "Transport",
        "question": "How can I apply for a college bus pass?",
        "answer": "Students can apply for a bus pass through the college transport office.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ028",
        "category": "Transport",
        "question": "Can I change my bus route?",
        "answer": "Route changes must be requested through the transport office and are subject to availability.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ029",
        "category": "Transport",
        "question": "Whom should I contact about a delayed college bus?",
        "answer": "Students should contact the transport coordinator for bus delay information.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ030",
        "category": "Transport",
        "question": "Are bus facilities available for all students?",
        "answer": "Bus facility availability depends on routes and seat capacity.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ031",
        "category": "Placements",
        "question": "Does the college provide placement assistance?",
        "answer": "The placement cell provides career guidance and placement assistance to eligible students.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ032",
        "category": "Placements",
        "question": "How can I register for campus placements?",
        "answer": "Students can register through the college placement cell.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ033",
        "category": "Placements",
        "question": "Are internships available for students?",
        "answer": "The placement cell shares internship opportunities when available.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ034",
        "category": "Placements",
        "question": "How can I prepare for placement interviews?",
        "answer": "Students can attend placement training sessions and practise aptitude, technical and communication skills.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ035",
        "category": "Placements",
        "question": "Where can I get placement updates?",
        "answer": "Placement announcements are shared through the placement cell and student communication channels.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ036",
        "category": "Attendance",
        "question": "How can I check my attendance?",
        "answer": "Students can check attendance records through the student portal.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ037",
        "category": "Attendance",
        "question": "Whom should I contact if my attendance is incorrect?",
        "answer": "Students should contact the concerned subject faculty to report attendance errors.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ038",
        "category": "Attendance",
        "question": "Can I apply for attendance correction?",
        "answer": "Attendance correction requests should be submitted to the concerned faculty with supporting details.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ039",
        "category": "Attendance",
        "question": "Where can I find attendance rules?",
        "answer": "Attendance rules are available in the student handbook and academic regulations.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ040",
        "category": "Attendance",
        "question": "Will I receive an attendance shortage notification?",
        "answer": "Students should monitor attendance through the student portal and college announcements.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ041",
        "category": "Student Services",
        "question": "How can I obtain a bonafide certificate?",
        "answer": "Students can request a bonafide certificate through the student administration office.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ042",
        "category": "Student Services",
        "question": "How can I get a transfer certificate?",
        "answer": "Students should submit a transfer certificate request to the college administration office.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ043",
        "category": "Student Services",
        "question": "How can I update my contact details?",
        "answer": "Students can request contact detail updates through the student administration office.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ044",
        "category": "Student Services",
        "question": "Where can I get my student identity card?",
        "answer": "Students can collect their identity cards from the student administration office.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ045",
        "category": "Student Services",
        "question": "How can I report a lost identity card?",
        "answer": "Students should report a lost identity card to the student administration office.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ046",
        "category": "General",
        "question": "Where can I find important college announcements?",
        "answer": "Important announcements are shared through the college notice board and student portal.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ047",
        "category": "General",
        "question": "How can I contact the college office?",
        "answer": "Students can contact the college office through the official communication channels.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ048",
        "category": "General",
        "question": "Is there a student grievance system?",
        "answer": "Students can submit grievances through the college student grievance cell.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ049",
        "category": "General",
        "question": "Where can I find the academic calendar?",
        "answer": "The academic calendar is published on the student portal.",
        "last_updated": "2026-12-01"
    },
    {
        "faq_id": "FAQ050",
        "category": "General",
        "question": "Whom should I contact for general student support?",
        "answer": "Students can contact the student support office for general assistance.",
        "last_updated": "2026-12-01"
    }
]

# Convert the FAQ data into a Pandas DataFrame
df = pd.DataFrame(faqs)

# Save the dataset as a CSV file
df.to_csv("data/faq.csv", index=False)

print("FAQ dataset created successfully!")
print("Total FAQ records:", len(df))
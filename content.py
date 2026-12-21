"""Edit the text here, then run:  python build.py"""

PROFILE = {
    "name": "Rathnesh M S",
    "role": "Web Developer",
    "intro": "B.Sc. Computer Science graduate (CGPA 9.45) building full-stack web apps, "
             "data dashboards and responsive interfaces with HTML, CSS, JavaScript and Python.",
    "email": "rathnesh2276@gmail.com",
    "phone": "+91 8438449371",  # use "" to hide it
    "location": "Tirunelveli, Tamil Nadu",
    "linkedin": "https://linkedin.com/in/rathnesh-m-s-42bb21409",
    "github": "https://github.com/rathnesh2876",
    "photo": "profile.jpg",          # small logo photo in the header
    "hero_photo": "portrait.jpg",    # big 3D photo on the home page
    "resume": "Rathnesh_CV.pdf",     # file inside files/
}

ABOUT = ("I build clean, maintainable web applications, connect front ends to APIs and databases, "
         "and test carefully before I ship.")

EDUCATION = [
    ("Bachelor of Science in Computer Science", "SRM Institute of Science and Technology, Tiruchirappalli",
     "06/2023 – 05/2026", "CGPA 9.45 / 10"),
]

INTERNSHIPS = [
    ("Software Web Development Intern", "Coderprofession, Tirunelveli", "05/2025 – 06/2025", [
        "Built responsive, cross-browser interfaces with HTML, CSS and JavaScript.",
        "Connected back-end services and databases to front-end components.",
        "Delivered two projects: E-Cart Gadget Shop and To-Do Task Manager.",
    ]),
    ("Frontend Development Intern", "Bavywise Networks, Tirunelveli", "05/2024 – 06/2024", [
        "Worked in agile sprints to build and refine web features.",
        "Fixed front-end bugs and browser compatibility issues.",
        "Contributed to the Road Damage Detection web application.",
    ]),
]

TRAINING = [
    ("30-Day Full Stack Development MasterClass", "NoviTech R&D Pvt. Ltd.", "07/2025 – 08/2025", []),
]

SKILLS = {
    "Languages": "Python, JavaScript, HTML5, CSS3",
    "Web development": "Front-end, responsive design, REST API integration, full-stack apps",
    "Databases": "DBMS, SQL, database connectivity and optimisation",
    "Tools and practices": "Streamlit, Git and GitHub, Agile, debugging and testing, clean code",
}

# image: file in images/ ("" = none).  link: URL or files/... ("" = none)
PROJECTS = [
    {"title": "Sales Forecasting Dashboard", "tech": "Python, Streamlit, Pandas, Prophet",
     "text": "Visualises historical sales and forecasts future demand, with filters by period and category.",
     "image": "sales.jpg", "link": "files/sales-project.pdf"},
    {"title": "Vaziro Tech", "tech": "AI chat studio, freelance",
     "text": "Vaziro Tech AI: a live-streaming AI chat studio I built as independent freelance work.",
     "image": "vaziro.jpg", "link": ""},
    {"title": "Vel Garlands", "tech": "Freelance client project, WhatsApp ordering",
     "text": "An online garland store I built for my client, where customers can order through WhatsApp.",
     "image": "vel-garlands.jpg", "link": ""},
    {"title": "Facebook Clone", "tech": "HTML, CSS, JavaScript",
     "text": "Responsive recreation of the news feed, profile and navigation.",
     "image": "facebook.jpg", "link": "files/facebook-project.pdf"},
]

# (title, issuer and date, file name without extension)
CERTIFICATES = [
    ("Python for Data Science (Elite)", "NPTEL, July – August 2025", "python"),
    ("Database Management System", "NPTEL, January – March 2025", "dbms"),
    ("National Qualifier Test, IT", "TCS iON, August 2025", "tcs"),
    ("Software Web Development Internship", "Coderprofession, 2025", "coderprofession"),
    ("Frontend Development Internship", "Bavywise Networks, 2024", "bavywise"),
    ("Full Stack Development MasterClass", "NoviTech, 2025", "novitech"),
    ("Provisional Marksheet", "SRM, 2026", "marksheet"),
]

# ---- Home page ----
STATS = [("9.45", "CGPA out of 10"), ("2", "Internships"), ("7", "Certificates and records")]

SERVICES = [
    ("Front-end engineering", "Responsive, cross-browser interfaces in HTML, CSS and JavaScript, written as clean, reusable code."),
    ("Full-stack applications", "Back-end services and databases connected to the front end, with smooth data flow from client to server."),
    ("API integration", "REST APIs wired into real features, so applications work with live data."),
    ("Data dashboards", "Python, Pandas and Streamlit tools that turn sales history into charts and forecasts."),
    ("Databases", "SQL, DBMS design, database connectivity and query optimisation."),
    ("Testing and debugging", "Structured testing and troubleshooting that reduces defects after deployment."),
]

PROCESS = [
    ("Understand", "Gather requirements and agree what the product must do."),
    ("Design", "Plan the screens, data and modules before writing code."),
    ("Build", "Ship in short agile cycles with modular, readable code."),
    ("Test and deploy", "Fix bugs, check browsers and performance, then release."),
]

STACK = ["Python", "JavaScript", "HTML5", "CSS3", "SQL", "REST API", "Streamlit", "Git"]

# Extra bullet points on the Projects page (key = project title)
POINTS = {
    "Vaziro Tech": ["Live-streaming chat with saved history",
        "Voice input and file upload", "Email OTP login, usage credits and payment unlock"],
    "Sales Forecasting Dashboard": ["Data preprocessing and forecasting logic with Pandas",
        "Dynamic charts and filters across time periods and categories", "Lightweight, deployable analytics tool"],
    "Vel Garlands": ["Coin, cardamom, wedding and currency garland categories",
        "Wishlist, cart and direct WhatsApp contact with QR", "Can be extended with API integration when needed"],
    "Facebook Clone": ["My very first project, kept here because it is close to my heart",
        "News feed, profile and navigation components",
        "Dynamic content rendering and UI state changes", "Multi-device responsive layout"],
}

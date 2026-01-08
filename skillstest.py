from pyscript import document

# Club dictionary
clubs = {
    "Robotics Club": {
        "description": "Build, create, and innovate, using mechanics and coding.",
        "meeting": "MWF Schedule, at 12:30 PM to 4:30 PM.",
        "location": "Robotics Room",
        "clubmod": "The Honored Loui Buj.",
        "numofmem": "25"
    },
    "Coding Club": {
        "description": "Learn programming through Python, web design, and problem solving.",
        "meeting": "Fridays, 3:30 PM to 5:00 PM.",
        "location": "Computer Lab 2",
        "clubmod": "Dr. Arjun Patel",
        "numofmem": "32"
    },
    "Art Club": {
        "description": "Express creativity through drawing, painting, and digital art.",
        "meeting": "Mondays, 3:00 PM to 4:30 PM.",
        "location": "Art Room",
        "clubmod": "Ms. Sofia Rivera",
        "numofmem": "18"
    },
    "Debate Club": {
        "description": "Practice public speaking, argumentation, and critical thinking.",
        "meeting": "Tuesdays, 3:15 PM to 4:45 PM.",
        "location": "Room 214",
        "clubmod": "Mr. Daniel Lee",
        "numofmem": "20"
    },
    "Fight 'Class' 3": {
        "description": "Separated into three divisions, with the first two being the same. All strive to be in Fight Class 3.",
        "meeting": "Every day, except weekends. No closing time, no opening times, twenty-four seven.",
        "location": "Outside School Grounds, Building #1.",
        "clubmod": "Jitae",
        "numofmem": "Fight Class 1: 23, Fight Class 2: 24, Fight Class 3: 13"
    }
}

# Populate dropdown
select = document.getElementById("club-select")
for club_name in clubs:
    option = document.createElement("option")
    option.value = club_name
    option.text = club_name
    select.appendChild(option)

def show_club_info(event=None):
    selected = select.value
    result = document.getElementById("club-info")

    if selected in clubs:
        club = clubs[selected]
        result.innerHTML = f"""
        <h4>{selected}</h4>
        <p><strong>Description:</strong> {club['description']}</p>
        <p><strong>Meeting Time:</strong> {club['meeting']}</p>
        <p><strong>Location:</strong> {club['location']}</p>
        <p><strong>Club Moderator:</strong> {club['clubmod']}</p>
        <p><strong>Number of Members:</strong> {club['numofmem']}</p>
        """
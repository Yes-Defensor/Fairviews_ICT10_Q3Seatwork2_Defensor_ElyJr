from pyscript import document
#for information to be placed depending what you picked.
clubs = {
    "ruby": {
        "team": "Hornets",
        "color": "ruby",
        "meeting": "Tuesday & Wednesday • 3:00–4:30 PM",
        "location": "Band Room",
        "advisor": "Mr. Emilio Alumno",
    },
    "emerald": {
        "team": "Bulldogs",
        "color": "emerald",
        "meeting": "Tuesday & Wednesday • 3:00–4:30 PM",
        "location": "Band Room",
        "advisor": "Mr. Emilio Alumno",
    },
    "topaz": {
        "team": "Yellow Tigers",
        "color": "topaz",
        "meeting": "Tuesday & Wednesday • 3:00–4:30 PM",
        "location": "Band Room",
        "advisor": "Mr. Emilio Alumno",
    },
    "sapphire": {
        "team": "Blue Bears",
        "color": "sapphire",
        "meeting": "Tuesday & Wednesday • 3:00–4:30 PM",
        "location": "Band Room",
        "advisor": "Mr. Emilio Alumno",
    }
} 
#getting values by document.getElementByID().value and displays what you chose and checks if some requirements are incomplete or completed before displaying your team
def show_club_info(event=None):
    club_key = document.getElementById("club").value
    medical = document.getElementById("medical").value
    registration = document.getElementById("registration").value
    level = document.getElementById("level").value

    club = clubs.get(club_key)

    output = document.getElementById("output")
    output.className = f"card club-card shadow-lg border-0 {club['color']}" if club else "card club-card shadow-lg border-0"
#statements (checks what is completed or whats not before seeing ur team)
    if not club:
        message = "❌ Club not found."
    elif medical == "no":
        message = "⚠️ You must submit a medical certificate."
    elif registration == "no":
        message = "⚠️ Please complete your registration."
    else:
        message = (
            f"🏅 {club_key.capitalize()} Club\n"
            f"🐾 Team: {club['team']}\n"
            f"📍 Location: {club['location']}\n"
            f"👨‍🏫 Advisor: {club['advisor']}\n"
            f"📅 Meeting: {club['meeting']}\n"
            f"🎓 Your Level: {level}"
        )

    output.querySelector(".card-body").innerText = message
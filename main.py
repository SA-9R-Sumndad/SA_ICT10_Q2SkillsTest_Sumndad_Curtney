from pyscript import display, document

# Define club information using dictionaries
club_info = {
            "chess": {
                "name": "Chess Club",
                "description": "Learn techniques and strategies to win in chess.",
                "meeting_time": "Every Tuesday, 2:30 - 4:00 PM",
                "location": "Room 215",
                "advisor": "Mr. Mondejar",
                "members": 15,
                "category": "Academic"
            },
            "drama": {
                "name": "Drama Club",
                "description": "Singing, acting, and dancing is all you need to have fun.",
                "meeting_time": "Every Tuesday and Thursday, 2:00 - 5:00 PM",
                "location": "Foro Romano Hall",
                "advisor": "Ms. Inigo",
                "members": 25,
                "category": "Arts"
            },
            "robotics": {
                "name": "Robotics Club",
                "description": "Can robots take over? Join our club to find out more.",
                "meeting_time": "Every Mpnday, 2:00 - 5:00 PM",
                "location": "Computer Lab",
                "advisor": "Ms. Onofre",
                "members": 13,
                "category": "Academic"
            },
            "debate": {
                "name": "Debate Club",
                "description": "The next step to being a lawyer.",
                "meeting_time": "Every Thursday, 3:00 - 5:00 PM",
                "location": "Room 107",
                "advisor": "Ms. Cantona",
                "members": 12,
                "category": "Academic"
            },
            "art": {
                "name": "Art Club",
                "description": "Explore various art mediums and techniques.",
                "meeting_time": "Every Wednesday, 2:30 - 4:30 PM",
                "location": "Art Room",
                "advisor": "Mr. LLanes",
                "members": 21,
                "category": "Arts"
            },
            "math": {
                "name": "Math Club",
                "description": "Solve and analyze math puzzles and equations.",
                "meeting_time": "Every Friday, 2:30 - 4:30",
                "location": "Room 221",
                "advisor": "Ms. Lim",
                "members": 17,
                "category": "Academic"
            },
            "science": {
                "name": "Science Club",
                "description": "Create new things with the power of science.",
                "meeting_time": "Every Friday, 2:30 - 4:30",
                "location": "Room 219",
                "advisor": "Mr. Lucena",
                "members": 18,
                "category": "Academic"
            },
            "volleyball": {
                "name": "Volleyball club",
                "description": "Dig, set, and spike.",
                "meeting_time": "Every Wednesday, 3:00 - 5:00",
                "location": "Quadrangle",
                "advisor": "Mr. Pena",
                "members": 12,
                "category": "Sports"
            },
            "basketball": {
                "name": "Basketball club",
                "description": "Dribble, shoot, and pass.",
                "meeting_time": "Every Monday, 3:00 - 5:00",
                "location": "Quadrangle",
                "advisor": "Mr. Sumaoang",
                "members": 17,
                "category": "Sports"
            },
            "badminton": {
                "name": "Badminton club",
                "description": "Serve, receive, and smash.",
                "meeting_time": "Every Friday, 3:00 - 5:00",
                "location": "Quadrangle",
                "advisor": "Mr. Mariano",
                "members": 16,
                "category": "Sports"
            }
        }
        
def show_club_info(e):
    selected_club = document.getElementById("club-select").value
    info = club_info.get(selected_club)

    if info is None:
        document.getElementById("club-info").innerHTML = "Please select a club."
        return

    output = f"""
    <b>{info['name']}</b><br>
    Description: {info['description']}<br>
    Meeting Time: {info['meeting_time']}<br>
    Location: {info['location']}<br>
    Advisor: {info['advisor']}<br>
    Number of Members: {info['members']}<br>
    Category: {info['category']}
    """

    document.getElementById("club-info").innerHTML = output
"""Rules: each project lists the interests and skills that match it. Edit freely."""
INTERESTS = ["Education", "Health", "Business", "Security", "Games", "Smart devices", "Farming", "Social good"]
SKILLS = ["Python", "Web (HTML/JS)", "Mobile apps", "Database", "AI / ML", "Networking", "Hardware"]
# name, interests, skills, minimum months, level (1 easy, 3 hard), first steps
PROJECTS = [
 ("Smart attendance system", ["Education"], ["Python", "AI / ML", "Database"], 4, 2, "Collect consented face photos; build the database; test recognition."),
 ("Study planner chatbot", ["Education"], ["Python"], 2, 1, "List student problems; write rules; build the chat screen."),
 ("Clinic appointment system", ["Health", "Business"], ["Web (HTML/JS)", "Database"], 3, 1, "Interview a clinic; draw the database; build booking first."),
 ("Medicine reminder app", ["Health", "Social good"], ["Mobile apps", "Database"], 3, 1, "Sketch screens; add reminders; test with real users."),
 ("Inventory and sales manager", ["Business"], ["Database", "Web (HTML/JS)"], 3, 1, "Visit a shop; list its records; build stock entry."),
 ("Phishing link detector", ["Security"], ["Python", "AI / ML"], 4, 2, "Find a labelled URL dataset; pick features; train a simple model."),
 ("Network intrusion monitor", ["Security"], ["Networking", "Python"], 5, 3, "Set up a lab network; capture traffic; write detection rules."),
 ("Educational puzzle game", ["Games", "Education"], ["Mobile apps"], 3, 2, "Design one level; playtest it; then add more."),
 ("Smart home controller", ["Smart devices"], ["Hardware", "Mobile apps"], 5, 3, "Order parts early; control one light; add the app."),
 ("Smart irrigation system", ["Farming", "Smart devices"], ["Hardware", "Python"], 5, 3, "Order a soil sensor; log readings; automate the pump."),
 ("Crop recommendation system", ["Farming"], ["Python", "AI / ML"], 3, 2, "Get soil and crop data; compare models; build the form."),
 ("Blood donor finder", ["Social good", "Health"], ["Web (HTML/JS)", "Database"], 3, 1, "Define donor records; protect contact details; add search."),
]

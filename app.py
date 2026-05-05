from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = "mahendra_portfolio_secret"
# Projects Data
projects = [
    {
        "id": 1,
        "title": "Notes Management System",
        "description": "Create, edit and manage notes efficiently.",
        "technologies": ["Python", "Flask", "MySQL", "HTML", "CSS", "Bootstrap", "JavaScript"],
        "demo": "https://Maahi1891.pythonanywhere.com",
        "github": "https://github.com/Mahe1891/Flask_deployment_Notes.git"
    },
    {
        "id": 2,
        "title": "Smart Cart",
        "description": "E-commerce cart with payment integration including user, admin, and super admin modules.",
        "technologies": ["Python", "Flask", "MySQL", "HTML", "CSS", "Bootstrap", "JavaScript", "Razorpay API"],
        "modules": {
            "user": {
                "name": "User Module",
                "demo": "https://mahendrasmartcart.pythonanywhere.com/user-login",
                "github": "https://github.com/Mahe1891/deploysmartcart.git"
            },
            "admin": {
                "name": "Admin Module",
                "demo": "https://mahendrasmartcart.pythonanywhere.com/admin-login",
                "github": "https://github.com/Mahe1891/deploysmartcart.git"
            },
            "superadmin": {
                "name": "Super Admin Module",
                "demo": "https://mahendrasmartcart.pythonanywhere.com/superadmin-login",
                "github": "https://github.com/Mahe1891/deploysmartcart.git"
            }
        }
    },
    {
        "id": 3,
        "title": "Employee Management System",
        "description": "A system to manage employee records, roles and operations efficiently.",
        "technologies": ["Python", "Flask", "MySQL", "HTML", "CSS", "Bootstrap", "JavaScript"],
        "demo": "https://MahendraEMP.pythonanywhere.com",
        "github": "https://github.com/Mahe1891/employee_finalcode_deployment.git"
    }
]

# Home Page
@app.route('/')
def home():
    skills = {
        "backend": ["Python"],
        "frontend": ["HTML", "CSS", "Bootstrap", "JavaScript"],
        "database": ["MySQL"],
        "framework": ["Flask"]
    }
    flash("Welcome to my Portfolio! 🚀", "success")
    return render_template("home.html", skills=skills)

# About Page
@app.route('/about')
def about():
    return render_template("about.html")

# Projects Page
@app.route('/projects')
def projects_page():
    return render_template("projects.html", projects=projects)

# Project Detail Page
@app.route('/project/<int:id>')
def project_detail(id):
    project = next((p for p in projects if p["id"] == id), None)
    return render_template("project_details.html", project=project)

# Smart Cart Modules Page
@app.route('/smartcart/modules')
def smartcart_modules():
    project = next((p for p in projects if p["title"] == "Smart Cart"), None)
    modules = project.get("modules", {}) if project else {}
    return render_template("smartcart_modules.html", modules=modules)

# Individual Module Pages
@app.route('/smartcart/<module>')
def module_detail(module):
    project = next((p for p in projects if p["title"] == "Smart Cart"), None)
    module_data = project["modules"].get(module) if project else None

    if not module_data:
        return "Module not found", 404

    return render_template(
        "module_detail.html",
        title=module_data["name"],
        demo=module_data["demo"],
        github=module_data["github"]
    )

# Run App
if __name__ == '__main__':
    app.run(debug=True)
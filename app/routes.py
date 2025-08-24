from flask import Blueprint, render_template
from .services import CertificationService

bp = Blueprint("main", __name__)

cert_service = CertificationService()

@bp.route("/")
def index():
    certifications = cert_service.get_certifications()
    return render_template("index.html", certifications=certifications)

@bp.route("/about")
def about():
    return render_template("about.html")

@bp.route("/contact")
def contact():
    return render_template("contact.html")

@bp.route("/certifications")
def certifications():
    return render_template("certifications.html")

@bp.route("/projects")
def projects():
    return render_template("projects.html")

@bp.route("/skills")
def skills():
    return render_template("skills.html")

@bp.route("/testimonials")
def testimonials():
    return render_template("testimonials.html")

@bp.route("/cv")
def cv():
    return render_template("cv.html")
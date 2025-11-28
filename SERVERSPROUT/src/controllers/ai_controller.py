from flask import Blueprint, render_template, request, redirect, url_for, flash

ai_bp = Blueprint('ai_bp', __name__)

# Dummy diagnostic and chat history for demo
diagnostics = ["Server running normally.", "No critical alerts.", "All backups are up-to-date."]
ai_history = [
    {"user": "How is my server?", "ai": "Your server is healthy and running optimally."}
]

@ai_bp.route("/ai", methods=["GET"])
def ai_panel():
    return render_template("ai.html", diagnostics=diagnostics, ai_history=ai_history)

@ai_bp.route("/ai/ask", methods=["POST"])
def ask_ai():
    user_query = request.form.get("user_query")
    ai_response = "This is an AI-generated response for: " + user_query
    ai_history.append({"user": user_query, "ai": ai_response})
    flash("AI response generated!", "success")
    return redirect(url_for("ai_bp.ai_panel"))

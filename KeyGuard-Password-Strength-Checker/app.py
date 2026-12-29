from datetime import datetime, timezone
from pathlib import Path

from flask import Flask, jsonify, render_template, request
from flask_sqlalchemy import SQLAlchemy

from config import Config

db = SQLAlchemy()


class AnalysisHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    strength = db.Column(db.String(20), nullable=False)
    score = db.Column(db.Integer, nullable=False)
    checked_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    db.init_app(app)

    with app.app_context():
        db.create_all()

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.get("/about")
    def about():
        return render_template("about.html")

    @app.get("/history")
    def history():
        entries = AnalysisHistory.query.order_by(AnalysisHistory.checked_at.desc()).limit(30).all()
        return render_template("history.html", entries=entries)

    @app.post("/history")
    def add_history():
        # Intentionally accept only summary information. Never send or store the password.
        payload = request.get_json(silent=True) or {}
        strength = payload.get("strength")
        score = payload.get("score")
        if strength not in {"Weak", "Medium", "Strong"} or not isinstance(score, int) or not 0 <= score <= 100:
            return jsonify({"error": "Invalid analysis summary."}), 400
        db.session.add(AnalysisHistory(strength=strength, score=score))
        db.session.commit()
        return jsonify({"saved": True}), 201

    @app.get("/settings")
    def settings():
        return render_template("settings.html")

    @app.errorhandler(404)
    def not_found(_error):
        return render_template("404.html"), 404

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=False)

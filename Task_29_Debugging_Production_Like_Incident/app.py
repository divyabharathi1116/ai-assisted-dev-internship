"""Flask Student Registration API with structured logging and error handling."""

import os
from pathlib import Path
from flask import Flask, jsonify, request

from logger_config import setup_logger
from student_service import DuplicateStudentError, StudentService


def create_app(log_file=None):
    """Create and configure the Student Registration API."""
    flask_app = Flask(__name__)
    default_log = Path(__file__).with_name("logs") / "app.log"
    logger = setup_logger(log_file=default_log if log_file is None else log_file)
    service = StudentService()

    flask_app.config["LOGGER"] = logger
    flask_app.config["SERVICE"] = service

    @flask_app.route("/health", methods=["GET"])
    def health():
        return jsonify({"status": "ok"}), 200

    @flask_app.route("/students", methods=["GET"])
    def get_students():
        students = service.list_students()
        return jsonify({"students": students, "count": len(students)}), 200

    @flask_app.route("/register", methods=["POST"])
    def register():
        data = request.get_json(silent=True)
        try:
            record = service.register_student(data)
            logger.info("Registered student_id=%s", record["id"])
            return jsonify({"message": "Student registered.", "student": record}), 201
        except ValueError as err:
            logger.warning("Validation error during registration: %s", err)
            return jsonify({"error": str(err)}), 400
        except DuplicateStudentError as err:
            logger.warning("Duplicate registration attempt rejected.")
            return jsonify({"error": str(err)}), 409
        except Exception as err:
            # Log exception type safely without exposing raw request payloads or secrets
            logger.error("Unhandled registration error (%s): %s", type(err).__name__, err)
            return jsonify({"error": "Internal server error. Please try again later."}), 500

    return flask_app


if __name__ == "__main__":
    app = create_app()
    port = int(os.getenv("PORT", "5000"))
    app.run(debug=False, port=port)

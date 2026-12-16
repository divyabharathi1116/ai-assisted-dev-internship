"""Flask web application for the Weather Information Dashboard."""

from flask import Flask, jsonify, render_template, request

from weather_service import InvalidCityError, WeatherServiceError, get_weather_for_city


def create_app():
    """Create and configure the Flask Weather Dashboard app."""
    flask_app = Flask(__name__)

    @flask_app.route("/", methods=["GET"])
    def index():
        return render_template("index.html")

    @flask_app.route("/api/weather", methods=["GET"])
    def weather_endpoint():
        city = request.args.get("city", "")
        if not city.strip():
            return jsonify({"error": "Please enter a city name."}), 400

        try:
            weather_data = get_weather_for_city(city)
            return jsonify(weather_data), 200
        except InvalidCityError as err:
            return jsonify({"error": str(err)}), 404
        except WeatherServiceError as err:
            return jsonify({"error": str(err)}), 503

    return flask_app


app = create_app()

if __name__ == "__main__":
    app.run(debug=False)

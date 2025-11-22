
from flask import Flask, jsonify, abort

from Task_1 import AIRPORT_DB

app = Flask(__name__)
app.json.sort_keys = False


@app.route('/airport/<icao>', methods=['GET'])
def get_airport_info(icao):
    """
    Retrieves airport information (ICAO, Name, Location) from the in-memory dictionary.
    Example URL: http://127.0.0.1:5000/airport/EFHK
    """
    icao_code = icao.upper()

    if icao_code in AIRPORT_DB:
        airport_data = AIRPORT_DB[icao_code]


        response_data = {
            "ICAO": icao_code,
            "Name": airport_data["Name"],
            "Location": airport_data["Location"]
        }

        return jsonify(response_data)
    else:

        abort(400, description=f"Airport code {icao_code} not found.")


if __name__ == '__main__':

    app.run(debug=True, host='127.0.0.1', port=5000)


import csv
from flask import Flask, jsonify, abort

app = Flask(__name__)
app.json.sort_keys = False




def is_prime(n):
    """Checks if a number is prime."""
    if n <= 1:
        return False

    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


@app.route('/prime_number/<int:number>', methods=['GET'])
def check_prime(number):
    """
    Tells whether a number is prime or not.
    Example URL: http://127.0.0.1:5000/prime_number/31
    """
    result = is_prime(number)

    response_data = {
        "Number": number,
        "isPrime": result
    }
    return jsonify(response_data)




def load_airport_data(file_path):
    """Reads the CSV file and returns a dictionary indexed by ICAO code."""
    airport_database = {}
    try:

        with open(file_path, mode='r', encoding='utf-8') as file:
            reader = csv.reader(file)


            for row in reader:
                if len(row) >= 3:
                    icao = row[0].upper()
                    airport_database[icao] = {
                        "Name": row[1],
                        "Location": row[2]
                    }
        print(f"Loaded {len(airport_database)} airport records from CSV.")
        return airport_database
    except FileNotFoundError:
        print(f"ERROR: File not found: {file_path}. Using mock data.")
        return {
            "EFHK": {"Name": "Helsinki-Vantaa Airport", "Location": "Helsinki"},
            "KJFK": {"Name": "John F. Kennedy Airport", "Location": "New York"}
        }



AIRPORT_DB = load_airport_data("airports (1).csv")

if __name__ == '__main__':

    app.run(debug=True, host='127.0.0.1', port=5000)
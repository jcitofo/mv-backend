from flask import Flask, request, jsonify, render_template
import os
import json

app = Flask(__name__)

# === PAGE DASHBOARD HTML ===
@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

# === PAGE STATUS AVEC JAUGES ===
@app.route('/status')
def status():
    return render_template('status.html')

# === PAGE ACCUEIL DE TEST (optionnel) ===
@app.route('/')
def home():
    return "Bienvenue dans l'API MV SIGYN"

# === GESTION GÉNÉRIQUE DES ENTRÉES ===
def save_entry(log_file, entry):
    logs = []
    if os.path.exists(log_file):
        with open(log_file, 'r') as file:
            logs = json.load(file)
    logs.append(entry)
    with open(log_file, 'w') as file:
        json.dump(logs, file, indent=4)


def load_entries(log_file):
    if os.path.exists(log_file):
        with open(log_file, 'r') as file:
            return json.load(file)
    return []


# === ROUTES FUEL ===
@app.route('/fuel-entry', methods=['POST'])
def fuel_entry():
    try:
        data = request.get_json(force=True)
        entry = {
            "date": data.get('date'),
            "quantity": data.get('quantity'),
            "fuel_type": data.get('fuel_type')
        }
        if not all(entry.values()):
            return jsonify({"message": "Données manquantes"}), 400
        save_entry('fuel_log.json', entry)
        print(f"✔️ Entrée carburant : {entry}")
        return jsonify({"message": "Entrée carburant enregistrée", "data": entry}), 201
    except Exception as e:
        return jsonify({"message": "Erreur serveur", "error": str(e)}), 500


@app.route('/fuel-entry', methods=['GET'])
def get_fuel_entries():
    return jsonify({"message": "Historique carburant", "entries": load_entries('fuel_log.json')}), 200


# === ROUTES HUILE MOTEUR ===
@app.route('/oil-entry', methods=['POST'])
def oil_entry():
    try:
        data = request.get_json(force=True)
        entry = {
            "date": data.get('date'),
            "quantity": data.get('quantity'),
            "oil_type": data.get('oil_type')
        }
        if not all(entry.values()):
            return jsonify({"message": "Données manquantes"}), 400
        save_entry('oil_log.json', entry)
        print(f"🛢️ Entrée huile moteur : {entry}")
        return jsonify({"message": "Entrée huile enregistrée", "data": entry}), 201
    except Exception as e:
        return jsonify({"message": "Erreur serveur", "error": str(e)}), 500


@app.route('/oil-entry', methods=['GET'])
def get_oil_entries():
    return jsonify({"message": "Historique huile moteur", "entries": load_entries('oil_log.json')}), 200


# === ROUTES NOURRITURE ===
@app.route('/food-entry', methods=['POST'])
def food_entry():
    try:
        data = request.get_json(force=True)
        entry = {
            "date": data.get('date'),
            "quantity": data.get('quantity')
        }
        if not all(entry.values()):
            return jsonify({"message": "Données manquantes"}), 400
        save_entry('food_log.json', entry)
        print(f"🍽️ Entrée nourriture : {entry}")
        return jsonify({"message": "Entrée nourriture enregistrée", "data": entry}), 201
    except Exception as e:
        return jsonify({"message": "Erreur serveur", "error": str(e)}), 500


@app.route('/food-entry', methods=['GET'])
def get_food_entries():
    return jsonify({"message": "Historique nourriture", "entries": load_entries('food_log.json')}), 200


# === ROUTES EAU DOUCE ===
@app.route('/water-entry', methods=['POST'])
def water_entry():
    try:
        data = request.get_json(force=True)
        entry = {
            "date": data.get('date'),
            "quantity": data.get('quantity')
        }
        if not all(entry.values()):
            return jsonify({"message": "Données manquantes"}), 400
        save_entry('water_log.json', entry)
        print(f"🚿 Entrée eau douce : {entry}")
        return jsonify({"message": "Entrée eau douce enregistrée", "data": entry}), 201
    except Exception as e:
        return jsonify({"message": "Erreur serveur", "error": str(e)}), 500


@app.route('/water-entry', methods=['GET'])
def get_water_entries():
    return jsonify({"message": "Historique eau douce", "entries": load_entries('water_log.json')}), 200


# === LANCEMENT SERVEUR ===
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5050, debug=True)

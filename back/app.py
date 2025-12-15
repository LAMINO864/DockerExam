import os
from flask import Flask, jsonify
import redis
from flask_cors import CORS

app = Flask(__name__)

CORS(app)

redisHost = os.environ.get("REDIS_HOST", "localhost")

# Configuration de la connexion Redis
# 'decode_responses=True' permet de recevoir des chaînes de caractères (str) au lieu d'octets (bytes)
r = redis.Redis(host=redisHost, port=6379, db=0, decode_responses=True)

KEY_NAME = 'mon_compteur'

@app.route('/')
def home():
    """Page d'accueil simple."""
    return "Bienvenue sur l'API Compteur Redis !"

@app.route('/compteur', methods=['GET'])
def get_counter():
    """Récupère la valeur actuelle."""
    valeur = r.get(KEY_NAME)
    
    # Si la valeur n'existe pas encore dans Redis, on l'initialise à 0
    if valeur is None:
        valeur = 0
    
    return jsonify({
        "message": "Valeur récupérée",
        "valeur": int(valeur)
    })

@app.route('/increment', methods=['POST'])
def increment_counter():
    """Incrémente la valeur (+1) et la stocke automatiquement."""
    # .incr() est atomique : Redis gère le +1 et le stockage en une seule opération sûre.
    nouvelle_valeur = r.incr(KEY_NAME)
    
    return jsonify({
        "message": "Compteur incrémenté",
        "valeur": nouvelle_valeur
    })

@app.route('/decrement', methods=['POST'])
def decrement_counter():
    """Décrémente la valeur (-1) et la stocke automatiquement."""
    nouvelle_valeur = r.decr(KEY_NAME)
    
    return jsonify({
        "message": "Compteur décrémenté",
        "valeur": nouvelle_valeur
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
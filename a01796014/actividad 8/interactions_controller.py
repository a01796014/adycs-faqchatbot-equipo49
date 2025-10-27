from flask import Flask, request, jsonify
from interactions_service import InteractionsService

app = Flask(__name__)

service = InteractionsService()

@app.route("/interactions", methods=["GET"])
def get_all_interactions():
    userEmail = request.args.get('userEmail')
    if userEmail:
        return jsonify(service.get_all_interactions_by_userEmail(userEmail))
    else:
        return jsonify(service.get_all_interactions())
    
@app.route("/interactions/<string:doc_id>", methods=["GET"])
def get_interaction_by_id(doc_id):
        return jsonify(service.get_interaction_by_id(doc_id))

@app.route("/interactions", methods=["POST"])
def create_interaction():
    return jsonify(service.create_interaction(request.json))

@app.route("/interactions/<string:doc_id>", methods=["PUT"])
def update_interaction(doc_id):
    return jsonify(service.update_interaction(doc_id, request.json))

@app.route("/interactions/<string:doc_id>", methods=["DELETE"])
def delete_interaction(doc_id):
    service.delete_interaction(doc_id)
    message = f"Interaction [ {doc_id} ] deleted successfully (idempotent service)."
    return jsonify({"message": "Interaction deleted successfully"})
    
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
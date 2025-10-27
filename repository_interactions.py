import firebase_admin
from firebase_admin import credentials, firestore


class InteractionsRepository:
    _connection = None
    
    def __init__(self):
        if self._connection is None:
            print('Creating connection to database...')
            cred = credentials.Certificate('6.- Sep 2025/Analísis y Diseño de Software/Activity8. Backend/firebase_config.json')
            firebase_admin.initialize_app(cred)
            self._connection = firestore.client()
            print('Connection created.')
            
    def get_all_interactions(self):
        interactions_ref = self._connection.collection('interactions')
        docs = interactions_ref.get()
        interactions = [{**doc.to_dict(), 'id': doc.id} for doc in docs]
        return interactions
    
    def get_interaction_by_id(self, doc_id):
        interaction_ref = self._connection.collection('interactions').document(doc_id)
        doc = interaction_ref.get()
        if doc.exists:
            return {**doc.to_dict(), 'id': doc.id}
        else:
            return None
    
    def get_all_interactions_by_userEmail(self, userEmail):
        interactions_ref = self._connection.collection('interactions')
        docs = interactions_ref.where('userEmail', '==', userEmail).get()
        interactions = [{**doc.to_dict(), 'id': doc.id} for doc in docs]
        return interactions
    
    def create_interaction(self, interaction):
        interactions_ref = self._connection.collection('interactions')
        doc_ref = interactions_ref.document()
        doc_ref.set(interaction)
        interaction['id'] = doc_ref.id
        return interaction
    
    def update_interaction(self, doc_id, interaction):
        interactions_ref = self._connection.collection('interactions').document(doc_id)
        interactions_ref.update(interaction)
        interaction['id'] = doc_id
        return interaction
    
    def delete_interaction(self, doc_id):
        interactions_ref = self._connection.collection('interactions').document(doc_id)
        interactions_ref.delete()
    
    def get_connection(self):
        return self._connection
    
    def close_connection(self):
        if self._connection:
            print('Closing connection to database...')
            self._connection.close()
            print('Database closed.')
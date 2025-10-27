from repository_interactions import InteractionsRepository

class InteractionsService:
    def __init__(self):
        self.repository = InteractionsRepository()
        
    def get_all_interactions(self):
        return self.repository.get_all_interactions()
    
    def get_interaction_by_id(self, doc_id):
        return self.repository.get_interaction_by_id(doc_id)
    
    def get_all_interactions_by_userEmail(self, userEmail):
        return self.repository.get_all_interactions_by_userEmail(userEmail)
    
    def create_interaction(self, interaction):
        return self.repository.create_interaction(interaction)
    
    def update_interaction(self, doc_id, interaction):
        return self.repository.update_interaction(doc_id, interaction)
    
    def delete_interaction(self, doc_id):
        print(f'Interaction [ {doc_id} ] deleted. (Idempotent service)')
        self.repository.delete_interaction(doc_id)

    def close_connection(self):
        self.repository.close_connection()
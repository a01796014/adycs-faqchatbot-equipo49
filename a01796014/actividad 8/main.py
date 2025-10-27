from interactions_service import InteractionsService

service = InteractionsService()

# GET all
print('\n\nGET all...')
interactions = service.get_all_interactions()
for i in interactions:
    print(i)

# GET by Id
print('\n\nGET by Id...')
interaction = service.get_interaction_by_id("ISLIv5tJ9cuGr4PceiEu")
print(interaction)

# GET "one(not really)", actually is a GET with filter.
print('\n\nGET with filter for user [ a01796014@tec.mx ]...')
interactions = service.get_all_interactions_by_userEmail('a01796014@tec.mx')
for i in interactions:
    print(i)
    
# Create interaction.
print('\n\nCreate interaction...')
interaction = {
    "userEmail": "user@example.com",
    "inputQuery": "test_1"
}
service.create_interaction(interaction)

# Update interaction.
print('\n\nUpdate interaction...')
interaction = {
    "userEmail": "update@test.com",
    "inputQuery": "UPDATE FROM DEMO 2"
}
service.update_interaction(doc_id='BFeJ8kPdoigLaMDdqmt5', interaction=interaction)

# Delte interaction.
print('\n\nDeleteinteraction...')
service.delete_interaction(doc_id='51qpcMmDrT8nGeSMz2hu')


# Close connection after execution.
service.close_connection()
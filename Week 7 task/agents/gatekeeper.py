class Gatekeeper:
    
    def receive(self, message):

        query = message.payload

        if not query:
            return "Invalid request"

        return {
            "status": "approved",
            "query": query
        }
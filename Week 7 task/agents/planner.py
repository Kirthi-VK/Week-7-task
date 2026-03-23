class Planner:
    
    def receive(self, message):

        query = message.payload["query"]

        plan = [
            "generate_content",
            "review_content"
        ]

        return {
            "query": query,
            "plan": plan
        }
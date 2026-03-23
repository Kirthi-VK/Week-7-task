class Reviewer:
    
    def receive(self, message):

        text = message.payload["content"]

        if len(text) < 20:
            return "Response too short"

        return {
            "final_output": text
        }
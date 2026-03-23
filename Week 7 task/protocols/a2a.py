class Message:
    def __init__(self, sender, receiver, task, payload):
        self.sender = sender
        self.receiver = receiver
        self.task = task
        self.payload = payload


class AgentBus:

    def __init__(self):
        self.agents = {}

    def register(self, name, agent):
        self.agents[name] = agent

    def send(self, message):

        receiver = self.agents.get(message.receiver)

        if receiver:
            return receiver.receive(message)

        raise Exception("Agent not found")
from protocols.a2a import AgentBus, Message
from agents.gatekeeper import Gatekeeper
from agents.planner import Planner
from agents.writer import Writer
from agents.reviewer import Reviewer

bus = AgentBus()

gatekeeper = Gatekeeper()
planner = Planner()
writer = Writer()
reviewer = Reviewer()

bus.register("gatekeeper", gatekeeper)
bus.register("planner", planner)
bus.register("writer", writer)
bus.register("reviewer", reviewer)


query = input("Enter your query: ")

msg1 = Message("user", "gatekeeper", "validate", query)
res1 = bus.send(msg1)

msg2 = Message("gatekeeper", "planner", "plan", res1)
res2 = bus.send(msg2)

msg3 = Message("planner", "writer", "write", res2)
res3 = bus.send(msg3)

msg4 = Message("writer", "reviewer", "review", res3)
res4 = bus.send(msg4)

print(res4)
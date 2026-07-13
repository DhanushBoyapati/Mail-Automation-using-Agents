def route_reply(state):

    if state["replied"]:
        return "replied"

    return "followup"
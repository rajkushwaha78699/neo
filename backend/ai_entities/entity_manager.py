class AIEntityManager:
    def __init__(self):
        self.entities = []

    def create_entity(self, name):
        self.entities.append(name)
        return f"AI entity '{name}' created."

entity_manager = AIEntityManager()

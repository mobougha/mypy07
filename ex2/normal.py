from ex0.creature import Creature
from .strategy import BattleStrategy


class NormalStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return True  # works for all creatures

    def act(self, creature: Creature) -> None:
        print(creature.attack())

from typing import cast
from ex0.creature import Creature
from ex1.capabilities import HealCapability
from .strategy import BattleStrategy, InvalidStrategyError


class DefensiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, HealCapability)

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise InvalidStrategyError(
                f"Invalid Creature '{creature.name}' for this defensive strategy"
            )

        print(creature.attack())
        print(cast(HealCapability, creature).heal())

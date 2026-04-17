from typing import cast
from ex0.creature import Creature
from ex1.capabilities import TransformCapability
from .strategy import BattleStrategy, InvalidStrategyError


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise InvalidStrategyError(
                f"Invalid Creature '{creature.name}' for this aggressive strategy"
            )

        tc = cast(TransformCapability, creature)
        print(tc.transform())
        print(creature.attack())
        print(tc.revert())

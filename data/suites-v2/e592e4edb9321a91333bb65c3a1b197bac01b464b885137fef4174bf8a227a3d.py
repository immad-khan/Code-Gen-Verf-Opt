import pytest
from solution import quidditch_scoreboard

CASES = [(['Appleby Arrows vs Montrose Magpies', 'Montrose Magpies: Quaffle goal, Montrose Magpies: Quaffle goal, Appleby Arrows: Quaffle goal, Appleby Arrows: Quaffle goal, Montrose Magpies: Haverstacking foul, Appleby Arrows: Quaffle goal, Appleby Arrows: Quaffle goal, Appleby Arrows: Quaffle goal, Appleby Arrows: Quaffle goal, Montrose Magpies: Caught Snitch'], 'Appleby Arrows: 60, Montrose Magpies: 140'), (['Pride of Portree vs Banchory Bangers', 'Pride of Portree: Quaffle goal, Pride of Portree: Caught Snitch'], 'Pride of Portree: 160, Banchory Bangers: 0'), (['Chudley Cannons vs Tutshill Tornados', 'Chudley Cannons: Blatching foul, Tutshill Tornados: Quaffle goal, Tutshill Tornados: Quaffle goal, Tutshill Tornados: Quaffle goal, Tutshill Tornados: Quaffle goal, Tutshill Tornados: Quaffle goal, Tutshill Tornados: Quaffle goal, Tutshill Tornados: Caught Snitch'], 'Chudley Cannons: -30, Tutshill Tornados: 210')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_quidditch_scoreboard(args, expected):
    assert quidditch_scoreboard(*args) == expected

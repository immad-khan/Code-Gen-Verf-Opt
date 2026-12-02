import pytest
from solution import group_groceries

CASES = [(['fruit_banana,vegetable_carrot,meat_chicken,drink_juice'], 'fruit:banana\nmeat:chicken\nother:juice\nvegetable:carrot'), (['fruit_banana,vegetable_carrot,fruit_apple,canned_sardines,drink_juice,fruit_orange'], 'fruit:apple,banana,orange\nmeat:\nother:juice,sardines\nvegetable:carrot'), (['vegetable_celery,meat_chicken,meat_beef,fruit_banana,vegetable_carrot,canned_sardines,drink_juice,frozen_fries,fruit_lemon'], 'fruit:banana,lemon\nmeat:beef,chicken\nother:fries,juice,sardines\nvegetable:carrot,celery')]
@pytest.mark.parametrize("args, expected", CASES, ids=["case-%04d" % i for i in range(len(CASES))])
def test_group_groceries(args, expected):
    assert group_groceries(*args) == expected

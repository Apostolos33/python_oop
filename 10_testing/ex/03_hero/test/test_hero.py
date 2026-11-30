from unittest import TestCase, main

from project.hero import Hero


class HeroTest(TestCase):
    user_name = "Test"
    level = 5
    health = 18.9
    damage = 24.3
    def setUp(self) -> None:
        self.hero = Hero(self.user_name, self.level, self.health, self.damage)

    def test_class_attributes_types(self):
        self.assertIsInstance(self.user_name, str)
        self.assertIsInstance(self.level, int)
        self.assertIsInstance(self.health, float)
        self.assertIsInstance(self.damage, float)

    def test_init(self):
        self.assertEqual(self.user_name, self.hero.username)
        self.assertEqual(self.level, self.hero.level)
        self.assertEqual(self.health, self.hero.health)
        self.assertEqual(self.damage, self.hero.damage)

    def test_battle_enemy_hero_has_the_same_name_raises(self):
        enemy = Hero(self.user_name, self.level, self.health, self.damage)

        with self.assertRaises(Exception) as ex:
            self.hero.battle(enemy)
        self.assertEqual("You cannot fight yourself", str(ex.exception))

    def test_battle_health_not_enough_raises(self):
        self.hero.health = 0
        enemy = Hero("test enemy", self.level, self.health, self.damage)
        with self.assertRaises(ValueError) as ex:
            self.hero.battle(enemy)
        self.assertEqual("Your health is lower than or equal to 0. You need to rest", str(ex.exception))
        self.hero.health = -1
        with self.assertRaises(ValueError) as ex:
            self.hero.battle(enemy)
        self.assertEqual("Your health is lower than or equal to 0. You need to rest", str(ex.exception))

    def test_battle_enemy_health_not_enough_raises(self):
        enemy = Hero("test enemy", self.level, self.health, self.damage)
        enemy.health = 0
        with self.assertRaises(ValueError) as ex:
            self.hero.battle(enemy)
        self.assertEqual(f"You cannot fight {enemy.username}. He needs to rest", str(ex.exception))
        enemy.health = -1
        with self.assertRaises(ValueError) as ex:
            self.hero.battle(enemy)
        self.assertEqual(f"You cannot fight {enemy.username}. He needs to rest", str(ex.exception))

    def test_battle_draw(self):
        enemy = Hero("test enemy", self.level, self.health, self.damage)
        result = self.hero.battle(enemy)
        self.assertEqual("Draw", result)
        self.assertEqual(-102.6, self.hero.health)

    def test_battle_hero_win(self):
        enemy = Hero("test enemy", 1, 1, 1)
        result = self.hero.battle(enemy)
        self.assertEqual("You win", result)
        self.assertEqual(22.9, self.hero.health)
        self.assertEqual(6, self.hero.level)
        self.assertEqual(29.3, self.hero.damage)

    def test_battle_hero_lose(self):
        enemy = Hero("test enemy", 100, 100, 100)
        self.hero.damage = 1
        result = self.hero.battle(enemy)
        self.assertEqual("You lose", result)
        self.assertEqual(100, enemy.health)
        self.assertEqual(101, enemy.level)
        self.assertEqual(105, enemy.damage)

    def test_str(self):
        expected = f"Hero {self.hero.username}: {self.level} lvl\n" \
               f"Health: {self.health}\n" \
               f"Damage: {self.damage}\n"
        self.assertEqual(expected, str(self.hero))

if __name__ == "__main__":
    main()
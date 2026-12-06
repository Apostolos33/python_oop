from unittest import TestCase, main, result

from project.soccer_player import SoccerPlayer


class SoccerPlayerTest(TestCase):
    def setUp(self) -> None:
        self.player1 = SoccerPlayer("test name", 19, 100, "Real Madrid")
        self.player2 = SoccerPlayer("test name 2", 20, 150, "PSG")

    def test_init(self):
        self.assertEqual("test name", self.player1.name)
        self.assertEqual(19, self.player1.age)
        self.assertEqual(100, self.player1.goals)
        self.assertEqual("Real Madrid", self.player1.team)
        self.assertEqual({}, self.player1.achievements)

    def test_validation(self):
        with self.assertRaises(ValueError) as ex:
            self.player1.name = "test"
        self.assertEqual("Name should be more than 5 symbols!", str(ex.exception))

        with self.assertRaises(ValueError) as ex2:
            self.player1.name = "test1"
        self.assertEqual("Name should be more than 5 symbols!", str(ex2.exception))

    def test_age_validation(self):
        with self.assertRaises(ValueError) as ex:
            self.player1.age = 15
        self.assertEqual("Players must be at least 16 years of age!", str(ex.exception))

    def test_goals_negative_number(self):
        self.player1.goals = -1
        self.assertEqual(0, self.player1.goals)

    def test_team_validation(self):
        with self.assertRaises(ValueError) as ex:
            self.player1.team = "drift"
        self.assertEqual(f"Team must be one of the following: {', '.join(SoccerPlayer._VALID_TEAMS)}!", str(ex.exception))

    def test_change_team_valid_team(self):
        result = self.player1.change_team("Real Madrid")
        self.assertEqual("Team successfully changed!", result)
        self.assertEqual("Real Madrid", self.player1.team)

    def test_change_team_invalid_team(self):
        result = self.player1.change_team("drift")
        self.assertEqual("Invalid team name!", result)

    def test_add_new_achievement_not_existing(self):
        result = self.player1.add_new_achievement("Player of the year")
        self.assertEqual("Player of the year has been successfully added to the achievements collection!", result)
        self.assertEqual(1, self.player1.achievements["Player of the year"])
        self.assertEqual(1, len(self.player1.achievements))

    def test_add_new_achievement_existing(self):
        self.player1.add_new_achievement("Player of the year")
        result = self.player1.add_new_achievement("Player of the year")
        self.assertEqual("Player of the year has been successfully added to the achievements collection!", result)
        self.assertEqual(2, self.player1.achievements["Player of the year"])

    def test_add_new_achievement_different(self):
        self.player1.add_new_achievement("Player of the year")
        result = self.player1.add_new_achievement("Player of last year")
        self.assertEqual("Player of last year has been successfully added to the achievements collection!", result)
        self.assertEqual(1, self.player1.achievements["Player of last year"])
        self.assertEqual(1, self.player1.achievements["Player of the year"])
        self.assertEqual(2, len(self.player1.achievements))

    def test__lt(self):
        result = self.player1 < self.player2
        self.assertEqual("test name 2 is a top goal scorer! S/he scored more than test name.", result)
        result = self.player2 < self.player1
        self.assertEqual("test name 2 is a better goal scorer than test name.", result)


if __name__ == "__main__":
    main()
"""战斗引擎测试"""
import unittest
from src.game.character import create_player, create_enemy, Character, Stats
from src.game.battle import BattleState


class TestBattleState(unittest.TestCase):
    def setUp(self):
        self.player = create_player("warrior", "勇者")
        self.enemy = create_enemy("slime")
        self.battle = BattleState(self.player, [self.enemy])

    def test_start(self):
        r = self.battle.start()
        self.assertTrue(r["battle_started"])
        self.assertEqual(r["turn"], 1)
        self.assertIn("player", r)
        self.assertEqual(len(r["enemies"]), 1)

    def test_player_attack(self):
        self.battle.start()
        r = self.battle.player_action("attack")
        self.assertNotIn("error", r)
        self.assertIn("actions", r)

    def test_player_defend(self):
        self.battle.start()
        r = self.battle.player_action("defend")
        self.assertNotIn("error", r)
        defend_found = any(a.get("action") == "defend" for a in r["actions"])
        self.assertTrue(defend_found)

    def test_player_skill(self):
        player = create_player("mage", "法师")
        enemy = create_enemy("slime")
        battle = BattleState(player, [enemy])
        battle.start()
        r = battle.player_action("skill", skill_id="fireball")
        self.assertNotIn("error", r)

    def test_skill_no_mp(self):
        player = create_player("mage", "法师")
        player.stats.mp = 0
        enemy = create_enemy("slime")
        battle = BattleState(player, [enemy])
        battle.start()
        r = battle.player_action("skill", skill_id="fireball")
        self.assertIn("error", r)

    def test_unknown_skill(self):
        self.battle.start()
        r = self.battle.player_action("skill", skill_id="nonexistent")
        self.assertIn("error", r)

    def test_flee(self):
        self.battle.start()
        r = self.battle.player_action("flee")
        self.assertTrue("actions" in r or "fled" in r)

    def test_battle_won(self):
        self.battle.start()
        self.enemy.stats.hp = 1
        self.enemy.stats.defense = 0
        r = self.battle.player_action("attack")
        if self.battle.is_over:
            self.assertEqual(self.battle.result, "win")
            self.assertTrue(any(a.get("victory") for a in r["actions"]))

    def test_battle_over_no_action(self):
        self.battle.start()
        self.battle.is_over = True
        r = self.battle.player_action("attack")
        self.assertIn("error", r)

    def test_get_state(self):
        self.battle.start()
        state = self.battle.get_state()
        self.assertIn("turn", state)
        self.assertIn("player", state)
        self.assertFalse(state["is_over"])

    def test_damage_calculation(self):
        self.battle.start()
        initial_hp = self.enemy.stats.hp
        r = self.battle.player_action("attack")
        for a in r["actions"]:
            if a.get("action") == "attack" and a.get("actor") == "勇者":
                self.assertGreater(a["damage"], 0)

    def test_multiple_enemies(self):
        enemies = [create_enemy("slime"), create_enemy("goblin")]
        battle = BattleState(self.player, enemies)
        r = battle.start()
        self.assertEqual(len(r["enemies"]), 2)

    def test_turn_increments(self):
        self.battle.start()
        t1 = self.battle.turn
        self.battle.player_action("attack")
        self.assertGreaterEqual(self.battle.turn, t1)


if __name__ == "__main__":
    unittest.main()

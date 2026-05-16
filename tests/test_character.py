"""角色系统测试"""
import unittest
from src.game.character import (
    Stats, Character, create_player, create_enemy,
    PLAYER_TEMPLATES, ENEMY_TEMPLATES,
)


class TestStats(unittest.TestCase):
    def test_defaults(self):
        s = Stats()
        self.assertEqual(s.hp, 100)
        self.assertEqual(s.max_hp, 100)

    def test_to_dict(self):
        s = Stats(hp=50, max_hp=100)
        d = s.to_dict()
        self.assertEqual(d["hp"], 50)
        self.assertEqual(len(d), 7)


class TestCharacter(unittest.TestCase):
    def test_defaults(self):
        c = Character(char_id="test", name="Test")
        self.assertEqual(c.level, 1)
        self.assertTrue(c.is_alive())

    def test_take_damage(self):
        c = Character(char_id="t", name="T", stats=Stats(hp=50, defense=10))
        dmg = c.take_damage(20)
        self.assertGreater(dmg, 0)
        self.assertLess(c.stats.hp, 50)

    def test_take_damage_minimum(self):
        c = Character(char_id="t", name="T", stats=Stats(hp=50, defense=100))
        dmg = c.take_damage(1)
        self.assertEqual(dmg, 1)

    def test_heal(self):
        c = Character(char_id="t", name="T", stats=Stats(hp=10, max_hp=50))
        healed = c.heal(30)
        self.assertEqual(healed, 30)
        self.assertEqual(c.stats.hp, 40)

    def test_heal_capped(self):
        c = Character(char_id="t", name="T", stats=Stats(hp=40, max_hp=50))
        healed = c.heal(30)
        self.assertEqual(healed, 10)
        self.assertEqual(c.stats.hp, 50)

    def test_use_mp(self):
        c = Character(char_id="t", name="T", stats=Stats(mp=20))
        self.assertTrue(c.use_mp(10))
        self.assertEqual(c.stats.mp, 10)

    def test_use_mp_insufficient(self):
        c = Character(char_id="t", name="T", stats=Stats(mp=5))
        self.assertFalse(c.use_mp(10))
        self.assertEqual(c.stats.mp, 5)

    def test_gain_exp(self):
        c = Character(char_id="t", name="T", exp_to_next=50)
        r = c.gain_exp(50)
        self.assertTrue(r["leveled_up"])
        self.assertEqual(c.level, 2)

    def test_death(self):
        c = Character(char_id="t", name="T", stats=Stats(hp=1, defense=0))
        c.take_damage(100)
        self.assertFalse(c.is_alive())

    def test_to_dict(self):
        c = Character(char_id="t", name="T")
        d = c.to_dict()
        self.assertIn("char_id", d)
        self.assertIn("stats", d)
        self.assertTrue(d["alive"])


class TestCreatePlayer(unittest.TestCase):
    def test_warrior(self):
        p = create_player("warrior", "测试战士")
        self.assertEqual(p.name, "测试战士")
        self.assertTrue(p.is_player)
        self.assertEqual(p.stats.max_hp, 120)

    def test_mage(self):
        p = create_player("mage", "")
        self.assertEqual(p.name, "法师")
        self.assertIn("fireball", p.skills)

    def test_rogue(self):
        p = create_player("rogue", "暗影")
        self.assertIn("backstab", p.skills)

    def test_invalid_class(self):
        with self.assertRaises(ValueError):
            create_player("paladin", "")


class TestCreateEnemy(unittest.TestCase):
    def test_slime(self):
        e = create_enemy("slime")
        self.assertFalse(e.is_player)
        self.assertEqual(e.level, 1)

    def test_dragon(self):
        e = create_enemy("dragon")
        self.assertEqual(e.stats.max_hp, 200)
        self.assertEqual(e.level, 5)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            create_enemy("boss")

    def test_templates_count(self):
        self.assertGreaterEqual(len(ENEMY_TEMPLATES), 4)
        self.assertGreaterEqual(len(PLAYER_TEMPLATES), 3)


if __name__ == "__main__":
    unittest.main()

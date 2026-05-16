"""角色系统 — 玩家/敌人属性、等级、经验"""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Stats:
    hp: int = 100
    max_hp: int = 100
    mp: int = 30
    max_mp: int = 30
    attack: int = 10
    defense: int = 5
    speed: int = 10

    def to_dict(self) -> dict:
        return {k: v for k, v in self.__dict__.items()}


@dataclass
class Character:
    char_id: str
    name: str
    level: int = 1
    exp: int = 0
    exp_to_next: int = 50
    stats: Stats = field(default_factory=Stats)
    sprite_key: str = ""
    is_player: bool = False
    skills: list[str] = field(default_factory=list)
    status_effects: list[dict] = field(default_factory=list)

    def gain_exp(self, amount: int) -> dict:
        self.exp += amount
        leveled = False
        while self.exp >= self.exp_to_next:
            self.exp -= self.exp_to_next
            self.level += 1
            self.exp_to_next = int(self.exp_to_next * 1.5)
            self._level_up_stats()
            leveled = True
        return {"leveled_up": leveled, "level": self.level, "exp": self.exp,
                "exp_to_next": self.exp_to_next}

    def _level_up_stats(self):
        s = self.stats
        s.max_hp += 10
        s.hp = s.max_hp
        s.max_mp += 5
        s.mp = s.max_mp
        s.attack += 2
        s.defense += 1
        s.speed += 1

    def is_alive(self) -> bool:
        return self.stats.hp > 0

    def take_damage(self, amount: int) -> int:
        actual = max(1, amount - self.stats.defense // 2)
        self.stats.hp = max(0, self.stats.hp - actual)
        return actual

    def heal(self, amount: int) -> int:
        old = self.stats.hp
        self.stats.hp = min(self.stats.max_hp, self.stats.hp + amount)
        return self.stats.hp - old

    def use_mp(self, cost: int) -> bool:
        if self.stats.mp < cost:
            return False
        self.stats.mp -= cost
        return True

    def to_dict(self) -> dict:
        return {
            "char_id": self.char_id, "name": self.name,
            "level": self.level, "exp": self.exp,
            "exp_to_next": self.exp_to_next,
            "stats": self.stats.to_dict(),
            "sprite_key": self.sprite_key,
            "is_player": self.is_player,
            "skills": self.skills,
            "alive": self.is_alive(),
        }


# --- 预定义角色模板 ---

PLAYER_TEMPLATES = {
    "warrior": {
        "name": "战士", "stats": Stats(hp=120, max_hp=120, mp=20, max_mp=20,
                                        attack=15, defense=8, speed=8),
        "skills": ["power_strike", "defend"],
        "sprite_key": "warrior",
    },
    "mage": {
        "name": "法师", "stats": Stats(hp=80, max_hp=80, mp=50, max_mp=50,
                                       attack=8, defense=3, speed=10),
        "skills": ["fireball", "ice_bolt", "heal"],
        "sprite_key": "mage",
    },
    "rogue": {
        "name": "盗贼", "stats": Stats(hp=90, max_hp=90, mp=30, max_mp=30,
                                        attack=12, defense=4, speed=15),
        "skills": ["backstab", "poison_blade"],
        "sprite_key": "rogue",
    },
}

ENEMY_TEMPLATES = {
    "slime": {
        "name": "史莱姆", "level": 1,
        "stats": Stats(hp=30, max_hp=30, mp=0, max_mp=0,
                       attack=6, defense=2, speed=5),
        "skills": [], "sprite_key": "slime",
        "exp_reward": 15,
    },
    "goblin": {
        "name": "哥布林", "level": 2,
        "stats": Stats(hp=50, max_hp=50, mp=10, max_mp=10,
                       attack=10, defense=4, speed=8),
        "skills": ["power_strike"], "sprite_key": "goblin",
        "exp_reward": 25,
    },
    "skeleton": {
        "name": "骷髅兵", "level": 3,
        "stats": Stats(hp=70, max_hp=70, mp=20, max_mp=20,
                       attack=14, defense=6, speed=7),
        "skills": ["power_strike", "ice_bolt"], "sprite_key": "skeleton",
        "exp_reward": 40,
    },
    "dragon": {
        "name": "暗龙", "level": 5,
        "stats": Stats(hp=200, max_hp=200, mp=50, max_mp=50,
                       attack=25, defense=12, speed=12),
        "skills": ["fireball", "power_strike", "defend"], "sprite_key": "dragon",
        "exp_reward": 100,
    },
}


def create_player(class_id: str, name: str) -> Character:
    template = PLAYER_TEMPLATES.get(class_id)
    if not template:
        raise ValueError(f"未知职业: {class_id}")
    import copy
    stats = copy.deepcopy(template["stats"])
    return Character(
        char_id=f"player_{class_id}",
        name=name or template["name"],
        stats=stats,
        skills=list(template["skills"]),
        sprite_key=template["sprite_key"],
        is_player=True,
    )


def create_enemy(enemy_id: str) -> Character:
    template = ENEMY_TEMPLATES.get(enemy_id)
    if not template:
        raise ValueError(f"未知敌人: {enemy_id}")
    import copy
    stats = copy.deepcopy(template["stats"])
    return Character(
        char_id=f"enemy_{enemy_id}",
        name=template["name"],
        level=template["level"],
        stats=stats,
        skills=list(template["skills"]),
        sprite_key=template["sprite_key"],
        is_player=False,
    )

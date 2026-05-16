"""技能系统 — 技能定义、伤害/治疗/buff效果"""
from __future__ import annotations
from dataclasses import dataclass
from enum import Enum


class SkillType(Enum):
    DAMAGE = "damage"
    HEAL = "heal"
    BUFF = "buff"
    DEBUFF = "debuff"


class TargetType(Enum):
    SINGLE_ENEMY = "single_enemy"
    ALL_ENEMIES = "all_enemies"
    SELF = "self"
    ALL_ALLIES = "all_allies"


@dataclass
class Skill:
    skill_id: str
    name: str
    desc: str
    skill_type: SkillType
    target_type: TargetType
    mp_cost: int
    power: int       # 基础威力
    element: str = "none"  # fire/ice/none

    def to_dict(self) -> dict:
        return {
            "skill_id": self.skill_id, "name": self.name,
            "desc": self.desc, "type": self.skill_type.value,
            "target": self.target_type.value,
            "mp_cost": self.mp_cost, "power": self.power,
            "element": self.element,
        }


SKILLS: dict[str, Skill] = {
    "power_strike": Skill("power_strike", "猛击", "强力物理攻击",
                           SkillType.DAMAGE, TargetType.SINGLE_ENEMY, 5, 20),
    "defend": Skill("defend", "防御", "提升防御力",
                     SkillType.BUFF, TargetType.SELF, 0, 5),
    "fireball": Skill("fireball", "火球术", "火焰魔法攻击",
                       SkillType.DAMAGE, TargetType.SINGLE_ENEMY, 10, 25, "fire"),
    "ice_bolt": Skill("ice_bolt", "冰锥术", "冰霜魔法攻击",
                       SkillType.DAMAGE, TargetType.SINGLE_ENEMY, 8, 18, "ice"),
    "heal": Skill("heal", "治疗术", "恢复HP",
                   SkillType.HEAL, TargetType.SELF, 8, 30),
    "backstab": Skill("backstab", "背刺", "高暴击攻击",
                       SkillType.DAMAGE, TargetType.SINGLE_ENEMY, 6, 22),
    "poison_blade": Skill("poison_blade", "毒刃", "攻击并施加中毒",
                           SkillType.DAMAGE, TargetType.SINGLE_ENEMY, 8, 15),
}


def get_skill(skill_id: str) -> Skill | None:
    return SKILLS.get(skill_id)

"""战斗引擎 — 回合制、速度排序、伤害计算"""
from __future__ import annotations
import random
from src.game.character import Character
from src.game.skills import Skill, SKILLS, SkillType, get_skill


from dataclasses import dataclass, field
from typing import Optional


class BattleState:
    """战斗状态机"""

    def __init__(self, player: Character, enemies: list[Character]):
        self.player = player
        self.enemies = [e for e in enemies]
        self.all_units = [player] + self.enemies
        self.turn: int = 0
        self.log: list[dict] = []
        self.is_over: bool = False
        self.result: str = ""  # "win" / "lose"
        self._defending: set[str] = set()  # char_ids defending this turn

    def start(self) -> dict:
        self.turn = 1
        order = self._turn_order()
        return {
            "battle_started": True,
            "turn": self.turn,
            "turn_order": [u.char_id for u in order],
            "player": self.player.to_dict(),
            "enemies": [e.to_dict() for e in self.enemies],
        }

    def _turn_order(self) -> list[Character]:
        alive = [u for u in self.all_units if u.is_alive()]
        return sorted(alive, key=lambda u: u.stats.speed, reverse=True)

    def player_action(self, action: str, skill_id: str = "",
                      target_idx: int = 0) -> dict:
        if self.is_over:
            return {"error": "战斗已结束", "result": self.result}

        results = []

        # Player action
        if action == "attack":
            target = self._get_enemy(target_idx)
            if not target:
                return {"error": "无效目标"}
            dmg = self._calc_damage(self.player, target)
            actual = target.take_damage(dmg)
            self._defending.discard(self.player.char_id)
            results.append({"actor": self.player.name, "action": "attack",
                            "target": target.name, "damage": actual,
                            "target_hp": target.stats.hp})

        elif action == "skill":
            skill = get_skill(skill_id)
            if not skill:
                return {"error": f"未知技能: {skill_id}"}
            if skill.skill_id not in self.player.skills:
                return {"error": f"未学会技能: {skill.name}"}
            if not self.player.use_mp(skill.mp_cost):
                return {"error": "MP不足"}
            result = self._execute_skill(self.player, skill, target_idx)
            results.append(result)

        elif action == "defend":
            self._defending.add(self.player.char_id)
            results.append({"actor": self.player.name, "action": "defend",
                            "message": f"{self.player.name} 进入防御姿态"})

        elif action == "flee":
            chance = 0.3 + self.player.stats.speed * 0.02
            if random.random() < chance:
                self.is_over = True
                self.result = "flee"
                return {"fled": True, "result": "flee"}
            results.append({"actor": self.player.name, "action": "flee",
                            "message": "逃跑失败！"})

        # Check if all enemies dead
        if all(not e.is_alive() for e in self.enemies):
            self.is_over = True
            self.result = "win"
            exp_gained = sum(
                getattr(e, '_exp_reward', 0) or
                ENEMY_TEMPLATES_EXP.get(e.char_id.replace("enemy_", ""), 10)
                for e in self.enemies)
            level_up = self.player.gain_exp(exp_gained)
            results.append({"victory": True, "exp_gained": exp_gained,
                            "level_up": level_up})
            self.log.extend(results)
            return {"turn": self.turn, "actions": results,
                    "player": self.player.to_dict(),
                    "enemies": [e.to_dict() for e in self.enemies],
                    "is_over": True, "result": "win"}

        # Enemy actions
        for enemy in self.enemies:
            if not enemy.is_alive():
                continue
            act = self._enemy_ai(enemy)
            results.append(act)

        # End of turn: reset defending, apply status effects
        self._defending.clear()
        self.turn += 1

        # Check if player dead
        if not self.player.is_alive():
            self.is_over = True
            self.result = "lose"
            results.append({"defeat": True, "message": "你被击败了..."})

        self.log.extend(results)
        return {
            "turn": self.turn,
            "actions": results,
            "player": self.player.to_dict(),
            "enemies": [e.to_dict() for e in self.enemies],
            "is_over": self.is_over,
            "result": self.result if self.is_over else None,
        }

    def _get_enemy(self, idx: int) -> Character | None:
        alive = [e for e in self.enemies if e.is_alive()]
        if 0 <= idx < len(alive):
            return alive[idx]
        return None

    def _calc_damage(self, attacker: Character, defender: Character) -> int:
        base = attacker.stats.attack
        variance = random.uniform(0.85, 1.15)
        is_defending = defender.char_id in self._defending
        def_mult = 0.5 if is_defending else 1.0
        damage = int(base * variance * def_mult)
        return max(1, damage)

    def _execute_skill(self, caster: Character, skill: Skill,
                       target_idx: int = 0) -> dict:
        if skill.skill_type == SkillType.DAMAGE:
            target = self._get_enemy(target_idx) if caster.is_player else self.player
            if not target:
                return {"actor": caster.name, "action": "skill",
                        "skill": skill.name, "message": "无有效目标"}
            power = skill.power + caster.stats.attack
            variance = random.uniform(0.85, 1.15)
            is_defending = target.char_id in self._defending
            def_mult = 0.5 if is_defending else 1.0
            damage = int(power * variance * def_mult)
            actual = target.take_damage(damage)
            return {"actor": caster.name, "action": "skill",
                    "skill": skill.name, "target": target.name,
                    "damage": actual, "element": skill.element,
                    "target_hp": target.stats.hp}

        elif skill.skill_type == SkillType.HEAL:
            heal_amt = skill.power
            healed = caster.heal(heal_amt)
            return {"actor": caster.name, "action": "skill",
                    "skill": skill.name, "target": caster.name,
                    "healed": healed, "target_hp": caster.stats.hp}

        elif skill.skill_type == SkillType.BUFF:
            if skill.skill_id == "defend":
                self._defending.add(caster.char_id)
            return {"actor": caster.name, "action": "skill",
                    "skill": skill.name, "message": f"{caster.name} 使用了{skill.name}"}

        return {"actor": caster.name, "action": "skill", "skill": skill.name}

    def _enemy_ai(self, enemy: Character) -> dict:
        # Simple AI: attack or use random skill
        if not enemy.skills or random.random() < 0.4:
            dmg = self._calc_damage(enemy, self.player)
            actual = self.player.take_damage(dmg)
            return {"actor": enemy.name, "action": "attack",
                    "target": self.player.name, "damage": actual,
                    "target_hp": self.player.stats.hp}
        else:
            skill_id = random.choice(enemy.skills)
            skill = get_skill(skill_id)
            if not skill or not enemy.use_mp(skill.mp_cost):
                dmg = self._calc_damage(enemy, self.player)
                actual = self.player.take_damage(dmg)
                return {"actor": enemy.name, "action": "attack",
                        "target": self.player.name, "damage": actual,
                        "target_hp": self.player.stats.hp}
            result = self._execute_skill(enemy, skill)
            return result

    def get_state(self) -> dict:
        return {
            "turn": self.turn,
            "is_over": self.is_over,
            "result": self.result,
            "player": self.player.to_dict(),
            "enemies": [e.to_dict() for e in self.enemies],
            "log_length": len(self.log),
        }


# Exp rewards for enemy templates
ENEMY_TEMPLATES_EXP = {
    "slime": 15, "goblin": 25, "skeleton": 40, "dragon": 100,
}

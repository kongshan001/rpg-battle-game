"""Flask Web Server — REST API + 前端静态文件"""
from __future__ import annotations
import json
import os
import sys

from flask import Flask, jsonify, request, send_from_directory

from src.game.character import Character, create_player, create_enemy, ENEMY_TEMPLATES
from src.game.battle import BattleState

app = Flask(__name__, static_folder=None)

# --- Game State ---
_current_player: Character | None = None
_current_battle: BattleState | None = None


# --- API Routes ---

@app.route("/api/classes", methods=["GET"])
def get_classes():
    from src.game.character import PLAYER_TEMPLATES
    return jsonify({
        "classes": [
            {"id": cid, "name": t["name"], "sprite": t["sprite_key"],
             "stats": t["stats"].to_dict(), "skills": t["skills"]}
            for cid, t in PLAYER_TEMPLATES.items()
        ]
    })


@app.route("/api/enemies", methods=["GET"])
def get_enemy_list():
    return jsonify({
        "enemies": [
            {"id": eid, "name": t["name"], "level": t["level"],
             "sprite": t["sprite_key"]}
            for eid, t in ENEMY_TEMPLATES.items()
        ]
    })


@app.route("/api/player/create", methods=["POST"])
def api_create_player():
    global _current_player
    data = request.get_json(force=True)
    class_id = data.get("class_id", "warrior")
    name = data.get("name", "")
    try:
        _current_player = create_player(class_id, name)
        return jsonify({"success": True, "player": _current_player.to_dict()})
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@app.route("/api/player", methods=["GET"])
def api_get_player():
    if not _current_player:
        return jsonify({"error": "未创建角色"}), 400
    return jsonify({"player": _current_player.to_dict()})


@app.route("/api/battle/start", methods=["POST"])
def api_battle_start():
    global _current_battle
    if not _current_player:
        return jsonify({"error": "未创建角色"}), 400
    _current_player.stats.hp = _current_player.stats.max_hp
    _current_player.stats.mp = _current_player.stats.max_mp
    data = request.get_json(force=True)
    enemy_ids = data.get("enemies", ["slime"])
    enemies = []
    for eid in enemy_ids:
        try:
            enemies.append(create_enemy(eid))
        except ValueError as e:
            return jsonify({"error": str(e)}), 400
    _current_battle = BattleState(_current_player, enemies)
    result = _current_battle.start()
    return jsonify(result)


@app.route("/api/battle/action", methods=["POST"])
def api_battle_action():
    if not _current_battle:
        return jsonify({"error": "无进行中的战斗"}), 400
    data = request.get_json(force=True)
    action = data.get("action", "attack")
    skill_id = data.get("skill_id", "")
    target_idx = data.get("target_idx", 0)
    result = _current_battle.player_action(action, skill_id, int(target_idx))
    return jsonify(result)


@app.route("/api/battle/state", methods=["GET"])
def api_battle_state():
    if not _current_battle:
        return jsonify({"error": "无进行中的战斗"}), 400
    return jsonify(_current_battle.get_state())


@app.route("/api/reset", methods=["POST"])
def api_reset():
    global _current_player, _current_battle
    _current_player = None
    _current_battle = None
    return jsonify({"reset": True})


# --- Static Files ---

STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")


@app.route("/")
def serve_index():
    return send_from_directory(STATIC_DIR, "index.html")


@app.route("/<path:path>")
def serve_static(path):
    return send_from_directory(STATIC_DIR, path)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", sys.argv[1] if len(sys.argv) > 1 else 5000))
    app.run(host="0.0.0.0", port=port)

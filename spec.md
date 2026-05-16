# TASK-001: Python+Web回合制RPG游戏

## 目标
实现一个基于 Python 后端 + Phaser.js 前端的回合制RPG游戏，包含2D角色精灵、游戏场景切换、回合制战斗系统。

## 技术栈
- **后端**: Python Flask，REST API 提供游戏逻辑
- **前端**: Phaser.js 3，2D精灵渲染 + 场景管理
- **通信**: 前端通过 fetch 调用后端 API

## 核心系统
1. **角色系统** — 玩家/敌人属性(HP/MP/ATK/DEF/SPD)、等级、经验
2. **场景系统** — 主菜单、城镇探索、野外战斗、战斗结算
3. **战斗系统** — 回合制(攻击/技能/防御/道具)、速度排序、伤害计算
4. **技能系统** — 多种技能(MP消耗、伤害/治疗/buff效果)
5. **精灵渲染** — Canvas绘制的像素风角色、待机/攻击/受击动画
6. **Web服务** — Flask REST API，前后端分离

## 项目结构
```
src/
├── game/
│   ├── character.py    # 角色类
│   ├── battle.py       # 战斗引擎
│   ├── skills.py       # 技能定义
│   └── scene.py        # 场景管理
├── web/
│   ├── server.py       # Flask API
│   └── static/         # 前端资源
│       ├── index.html
│       ├── js/
│       │   ├── game.js         # Phaser入口
│       │   ├── scenes/         # Phaser场景
│       │   └── battle_ui.js    # 战斗UI
│       ├── assets/
│       │   ├── sprites/        # 精灵图
│       │   └── backgrounds/    # 场景背景
│       └── css/style.css
└── tests/
```

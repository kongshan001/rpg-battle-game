// RPG Turn-Based Battle Game — Phaser 3
const GAME_W = 640, GAME_H = 480;

// --- Pixel Sprite Generator ---
function generatePixelTexture(scene, key, w, h, drawFn) {
    const canvas = scene.textures.createCanvas(key, w, h);
    const ctx = canvas.getContext();
    drawFn(ctx, w, h);
    canvas.refresh();
}

function drawWarrior(ctx, w, h) {
    // Body (blue armor)
    ctx.fillStyle = '#3355aa';
    ctx.fillRect(12, 16, 8, 12);
    // Head
    ctx.fillStyle = '#ffcc99';
    ctx.fillRect(13, 8, 6, 7);
    // Helmet
    ctx.fillStyle = '#888';
    ctx.fillRect(12, 6, 8, 4);
    // Sword
    ctx.fillStyle = '#ccc';
    ctx.fillRect(22, 10, 2, 14);
    ctx.fillStyle = '#aa8833';
    ctx.fillRect(21, 22, 4, 2);
    // Shield
    ctx.fillStyle = '#6644aa';
    ctx.fillRect(6, 16, 6, 8);
    ctx.fillStyle = '#8866cc';
    ctx.fillRect(7, 17, 4, 6);
    // Legs
    ctx.fillStyle = '#553322';
    ctx.fillRect(13, 28, 3, 4);
    ctx.fillRect(17, 28, 3, 4);
    // Eyes
    ctx.fillStyle = '#000';
    ctx.fillRect(14, 11, 1, 1);
    ctx.fillRect(17, 11, 1, 1);
}

function drawMage(ctx, w, h) {
    // Robe (purple)
    ctx.fillStyle = '#7744aa';
    ctx.fillRect(11, 14, 10, 16);
    // Head
    ctx.fillStyle = '#ffcc99';
    ctx.fillRect(13, 8, 6, 6);
    // Hat
    ctx.fillStyle = '#5522aa';
    ctx.fillRect(11, 2, 10, 6);
    ctx.fillRect(14, 0, 4, 3);
    // Staff
    ctx.fillStyle = '#885522';
    ctx.fillRect(22, 6, 2, 22);
    ctx.fillStyle = '#44aaff';
    ctx.fillRect(21, 4, 4, 4);
    // Eyes
    ctx.fillStyle = '#000';
    ctx.fillRect(14, 10, 1, 1);
    ctx.fillRect(17, 10, 1, 1);
}

function drawRogue(ctx, w, h) {
    // Body (dark green)
    ctx.fillStyle = '#336633';
    ctx.fillRect(12, 15, 8, 12);
    // Head
    ctx.fillStyle = '#ffcc99';
    ctx.fillRect(13, 8, 6, 6);
    // Hood
    ctx.fillStyle = '#224422';
    ctx.fillRect(12, 6, 8, 4);
    // Daggers
    ctx.fillStyle = '#ccc';
    ctx.fillRect(6, 18, 2, 8);
    ctx.fillRect(24, 18, 2, 8);
    // Cape
    ctx.fillStyle = '#225522';
    ctx.fillRect(11, 14, 2, 10);
    // Legs
    ctx.fillStyle = '#443322';
    ctx.fillRect(13, 27, 3, 4);
    ctx.fillRect(17, 27, 3, 4);
    // Eyes
    ctx.fillStyle = '#000';
    ctx.fillRect(14, 10, 1, 1);
    ctx.fillRect(17, 10, 1, 1);
}

function drawSlime(ctx, w, h) {
    ctx.fillStyle = '#44cc44';
    ctx.fillRect(10, 18, 12, 10);
    ctx.fillRect(12, 14, 8, 4);
    ctx.fillStyle = '#33aa33';
    ctx.fillRect(12, 22, 8, 4);
    ctx.fillStyle = '#fff';
    ctx.fillRect(13, 16, 3, 3);
    ctx.fillRect(18, 16, 3, 3);
    ctx.fillStyle = '#000';
    ctx.fillRect(14, 17, 1, 1);
    ctx.fillRect(19, 17, 1, 1);
}

function drawGoblin(ctx, w, h) {
    ctx.fillStyle = '#669933';
    ctx.fillRect(12, 14, 8, 14);
    ctx.fillStyle = '#558822';
    ctx.fillRect(13, 8, 6, 6);
    // Ears
    ctx.fillRect(10, 10, 3, 3);
    ctx.fillRect(19, 10, 3, 3);
    // Club
    ctx.fillStyle = '#885533';
    ctx.fillRect(22, 10, 3, 12);
    ctx.fillRect(23, 8, 4, 4);
    // Eyes
    ctx.fillStyle = '#ff0';
    ctx.fillRect(14, 11, 2, 2);
    ctx.fillRect(17, 11, 2, 2);
    // Legs
    ctx.fillStyle = '#557722';
    ctx.fillRect(13, 28, 3, 4);
    ctx.fillRect(17, 28, 3, 4);
}

function drawSkeleton(ctx, w, h) {
    ctx.fillStyle = '#ddd';
    ctx.fillRect(13, 8, 6, 6); // skull
    ctx.fillRect(14, 14, 4, 10); // spine
    ctx.fillRect(10, 16, 12, 2); // ribs
    ctx.fillRect(10, 18, 2, 6);
    ctx.fillRect(20, 18, 2, 6);
    // Sword
    ctx.fillStyle = '#aaa';
    ctx.fillRect(22, 8, 2, 16);
    // Legs
    ctx.fillStyle = '#ccc';
    ctx.fillRect(13, 24, 2, 6);
    ctx.fillRect(17, 24, 2, 6);
    // Eyes
    ctx.fillStyle = '#f00';
    ctx.fillRect(14, 10, 1, 2);
    ctx.fillRect(17, 10, 1, 2);
}

function drawDragon(ctx, w, h) {
    // Body
    ctx.fillStyle = '#442244';
    ctx.fillRect(8, 12, 16, 14);
    // Head
    ctx.fillStyle = '#553355';
    ctx.fillRect(4, 6, 10, 8);
    // Wings
    ctx.fillStyle = '#663366';
    ctx.fillRect(2, 10, 6, 10);
    ctx.fillRect(24, 10, 6, 10);
    // Eyes
    ctx.fillStyle = '#ff4';
    ctx.fillRect(6, 8, 2, 2);
    ctx.fillRect(10, 8, 2, 2);
    // Horns
    ctx.fillStyle = '#888';
    ctx.fillRect(4, 4, 2, 4);
    ctx.fillRect(12, 4, 2, 4);
    // Tail
    ctx.fillStyle = '#442244';
    ctx.fillRect(24, 20, 6, 2);
    ctx.fillRect(28, 22, 4, 2);
    // Legs
    ctx.fillRect(10, 26, 4, 4);
    ctx.fillRect(18, 26, 4, 4);
    // Fire breath
    ctx.fillStyle = '#f80';
    ctx.fillRect(0, 10, 4, 2);
}

const SPRITE_DRAW = {
    warrior: drawWarrior, mage: drawMage, rogue: drawRogue,
    slime: drawSlime, goblin: drawGoblin, skeleton: drawSkeleton,
    dragon: drawDragon,
};

// --- Scenes ---

class BootScene extends Phaser.Scene {
    constructor() { super('Boot'); }
    create() {
        // Generate all sprite textures
        for (const [key, fn] of Object.entries(SPRITE_DRAW)) {
            generatePixelTexture(this, key, 32, 32, fn);
        }
        // Background textures
        this._makeBg('bg_grass', '#2a4a2a', '#1a3a1a');
        this._makeBg('bg_cave', '#2a2a3a', '#1a1a2a');
        this._makeBg('bg_dark', '#1a1a1a', '#0a0a0a');
        this.scene.start('Menu');
    }
    _makeBg(key, c1, c2) {
        const canvas = this.textures.createCanvas(key, GAME_W, GAME_H);
        const ctx = canvas.getContext();
        ctx.fillStyle = c1;
        ctx.fillRect(0, 0, GAME_W, GAME_H);
        ctx.fillStyle = c2;
        for (let i = 0; i < 40; i++) {
            const x = Math.random() * GAME_W, y = Math.random() * GAME_H;
            ctx.fillRect(x, y, 4 + Math.random()*8, 4 + Math.random()*8);
        }
        canvas.refresh();
    }
}

class MenuScene extends Phaser.Scene {
    constructor() { super('Menu'); }
    create() {
        this.add.image(GAME_W/2, GAME_H/2, 'bg_grass');
        this.add.text(GAME_W/2, 60, '回合制RPG', {
            fontSize: '32px', fontFamily: 'Arial', color: '#fff',
            stroke: '#000', strokeThickness: 4
        }).setOrigin(0.5);

        this.add.text(GAME_W/2, 110, 'Python + Phaser.js', {
            fontSize: '14px', color: '#aaa'
        }).setOrigin(0.5);

        const classes = ['warrior', 'mage', 'rogue'];
        const labels = ['战士 (Warrior)', '法师 (Mage)', '盗贼 (Rogue)'];
        const colors = [0x3355aa, 0x7744aa, 0x336633];

        classes.forEach((cls, i) => {
            const bx = 120 + i * 180, by = 220;
            const bg = this.add.rectangle(bx, by, 140, 160, colors[i], 0.6)
                .setStrokeStyle(2, 0xffffff, 0.5).setInteractive({useHandCursor: true});
            this.add.sprite(bx, by - 30, cls).setScale(3);
            this.add.text(bx, by + 40, labels[i], {
                fontSize: '14px', color: '#fff'
            }).setOrigin(0.5);
            bg.on('pointerover', () => bg.setFillStyle(colors[i], 0.9));
            bg.on('pointerout', () => bg.setFillStyle(colors[i], 0.6));
            bg.on('pointerdown', () => this._selectClass(cls));
        });

        this.add.text(GAME_W/2, 420, '选择职业开始游戏', {
            fontSize: '16px', color: '#ffcc00'
        }).setOrigin(0.5);
    }
    async _selectClass(cls) {
        try {
            const res = await fetch('/api/player/create', {
                method: 'POST', headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({class_id: cls, name: ''})
            });
            const data = await res.json();
            if (data.success) {
                this.scene.start('BattleSelect', {player: data.player});
            }
        } catch(e) { console.error(e); }
    }
}

class BattleSelectScene extends Phaser.Scene {
    constructor() { super('BattleSelect'); }
    init(data) { this.playerData = data.player; }
    create() {
        this.add.image(GAME_W/2, GAME_H/2, 'bg_grass');
        this.add.text(GAME_W/2, 40, '选择对手', {
            fontSize: '24px', color: '#fff', stroke: '#000', strokeThickness: 3
        }).setOrigin(0.5);

        const enemies = ['slime', 'goblin', 'skeleton', 'dragon'];
        const labels = ['史莱姆 Lv1', '哥布林 Lv2', '骷髅兵 Lv3', '暗龙 Lv5'];
        const bgs = ['bg_grass', 'bg_grass', 'bg_cave', 'bg_dark'];

        enemies.forEach((eid, i) => {
            const bx = 100 + i * 140, by = 200;
            const rect = this.add.rectangle(bx, by, 110, 140, 0x333, 0.7)
                .setStrokeStyle(2, 0xffffff, 0.3).setInteractive({useHandCursor: true});
            this.add.sprite(bx, by - 20, eid).setScale(3);
            this.add.text(bx, by + 40, labels[i], {
                fontSize: '12px', color: '#fff'
            }).setOrigin(0.5);
            rect.on('pointerdown', () => this._startBattle(eid, bgs[i]));
            rect.on('pointerover', () => rect.setFillStyle(0x555, 0.8));
            rect.on('pointerout', () => rect.setFillStyle(0x333, 0.7));
        });

        // Player info
        this.add.text(GAME_W/2, 360, `${this.playerData.name} Lv${this.playerData.level}`, {
            fontSize: '16px', color: '#ffcc00'
        }).setOrigin(0.5);
        this.add.text(GAME_W/2, 390,
            `HP:${this.playerData.stats.hp}/${this.playerData.stats.max_hp}  MP:${this.playerData.stats.mp}/${this.playerData.stats.max_mp}`, {
            fontSize: '13px', color: '#aaa'
        }).setOrigin(0.5);
    }
    async _startBattle(enemyId, bg) {
        try {
            const res = await fetch('/api/battle/start', {
                method: 'POST', headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({enemies: [enemyId]})
            });
            const data = await res.json();
            if (data.battle_started) {
                this.scene.start('Battle', {state: data, bg: bg});
            }
        } catch(e) { console.error(e); }
    }
}

class BattleScene extends Phaser.Scene {
    constructor() { super('Battle'); }
    init(data) {
        this.battleData = data.state;
        this.bgKey = data.bg || 'bg_grass';
        this.animating = false;
        this.actionLog = [];
    }
    create() {
        this.add.image(GAME_W/2, GAME_H/2, this.bgKey);

        // Draw player sprite (left side, large)
        const pSprite = this.add.sprite(120, 240, this.battleData.player.sprite_key).setScale(6);

        // Draw enemies (right side)
        this.enemySprites = [];
        this.battleData.enemies.forEach((e, i) => {
            const sp = this.add.sprite(480 + i * 40, 200 - i * 30, e.sprite_key).setScale(5);
            this.enemySprites.push(sp);
        });

        // HP/MP bars
        this._drawBars();

        // Action log
        this.logText = this.add.text(20, 340, '', {
            fontSize: '13px', color: '#fff', stroke: '#000', strokeThickness: 2,
            wordWrap: {width: 380}
        });

        // Action buttons
        this._drawActionButtons();
    }

    _drawBars() {
        const p = this.battleData.player;
        // Player HP bar
        this.add.text(30, 290, 'HP', {fontSize: '11px', color: '#fff'});
        this.playerHpBg = this.add.rectangle(80, 296, 120, 10, 0x333).setStrokeStyle(1, 0x666);
        this.playerHpBar = this.add.rectangle(80 - 60*(1 - p.stats.hp/p.stats.max_hp), 296,
            120 * p.stats.hp / p.stats.max_hp, 8, 0x44cc44);
        this.playerHpText = this.add.text(145, 290,
            `${p.stats.hp}/${p.stats.max_hp}`, {fontSize: '11px', color: '#8f8'});

        // Player MP bar
        this.add.text(30, 308, 'MP', {fontSize: '11px', color: '#fff'});
        this.add.rectangle(80, 314, 120, 10, 0x333).setStrokeStyle(1, 0x666);
        this.playerMpBar = this.add.rectangle(80, 314,
            120 * p.stats.mp / p.stats.max_mp, 8, 0x4488ff);

        // Enemy HP
        this.enemyHpTexts = [];
        this.battleData.enemies.forEach((e, i) => {
            const t = this.add.text(420, 250 + i * 20,
                `${e.name} HP:${e.stats.hp}/${e.stats.max_hp}`, {
                fontSize: '12px', color: '#faa'
            });
            this.enemyHpTexts.push(t);
        });
    }

    _updateBars() {
        const p = this.battleData.player;
        const hpPct = Math.max(0, p.stats.hp / p.stats.max_hp);
        this.playerHpBar.width = 120 * hpPct;
        this.playerHpBar.x = 80 - 60 * (1 - hpPct);
        this.playerHpBar.fillColor = hpPct > 0.5 ? 0x44cc44 : hpPct > 0.2 ? 0xcccc44 : 0xcc4444;
        this.playerHpText.setText(`${p.stats.hp}/${p.stats.max_hp}`);
        this.playerMpBar.width = 120 * Math.max(0, p.stats.mp / p.stats.max_mp);

        this.battleData.enemies.forEach((e, i) => {
            if (this.enemyHpTexts[i]) {
                this.enemyHpTexts[i].setText(
                    `${e.name} HP:${e.stats.hp}/${e.stats.max_hp}`);
            }
        });
    }

    _drawActionButtons() {
        if (this.battleData.is_over) {
            this.add.text(GAME_W/2, GAME_H/2, this.battleData.result === 'win' ? '胜利！' : '战败...',
                {fontSize: '36px', color: '#ffcc00', stroke: '#000', strokeThickness: 4}).setOrigin(0.5);
            const btn = this.add.text(GAME_W/2, GAME_H/2 + 60, '[ 返回 ]', {
                fontSize: '18px', color: '#fff', stroke: '#000', strokeThickness: 2
            }).setOrigin(0.5).setInteractive({useHandCursor: true});
            btn.on('pointerdown', () => this.scene.start('BattleSelect', {player: this.battleData.player}));
            return;
        }

        const actions = [
            {label: '攻击', action: 'attack', color: 0xcc4444},
            {label: '技能', action: 'skill', color: 0x4444cc},
            {label: '防御', action: 'defend', color: 0x44aa44},
            {label: '逃跑', action: 'flee', color: 0x888888},
        ];
        const btnY = 450;
        actions.forEach((a, i) => {
            const bx = 80 + i * 140;
            const rect = this.add.rectangle(bx, btnY, 110, 32, a.color, 0.7)
                .setStrokeStyle(1, 0xffffff, 0.4).setInteractive({useHandCursor: true});
            this.add.text(bx, btnY, a.label, {fontSize: '14px', color: '#fff'}).setOrigin(0.5);
            rect.on('pointerdown', () => this._doAction(a.action));
            rect.on('pointerover', () => rect.setFillStyle(a.color, 1));
            rect.on('pointerout', () => rect.setFillStyle(a.color, 0.7));
        });
    }

    async _doAction(action) {
        if (this.animating || this.battleData.is_over) return;
        this.animating = true;

        let skillId = '';
        if (action === 'skill') {
            // Simple: use first available skill
            const skills = this.battleData.player.skills;
            if (skills.length === 0) {
                this.logText.setText('没有可用技能！');
                this.animating = false;
                return;
            }
            skillId = skills[0];
        }

        try {
            const res = await fetch('/api/battle/action', {
                method: 'POST', headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({action, skill_id: skillId, target_idx: 0})
            });
            const data = await res.json();
            if (data.error) {
                this.logText.setText(data.error);
                this.animating = false;
                return;
            }

            // Update state
            this.battleData = data;

            // Show action log
            const msgs = (data.actions || []).map(a => {
                if (a.damage) return `${a.actor} → ${a.target}: ${a.damage}伤害`;
                if (a.healed) return `${a.actor} 使用${a.skill}: 恢复${a.healed}HP`;
                if (a.victory) return `胜利！获得${a.exp_gained}经验`;
                if (a.defeat) return a.message;
                return a.message || '';
            }).filter(Boolean).join('\n');
            this.logText.setText(msgs);

            this._updateBars();

            // Animate hit flash
            if (data.actions) {
                for (const act of data.actions) {
                    if (act.damage && act.target === this.battleData.player?.name) {
                        this._flashSprite(this.children.list.find(c =>
                            c.texture && c.texture.key === this.battleData.player?.sprite_key), 0xff0000);
                    }
                }
            }

            // Rebuild UI if battle over
            if (data.is_over) {
                this.time.delayedCall(1000, () => {
                    this._clearButtons();
                    this._drawActionButtons();
                });
            }
        } catch(e) {
            this.logText.setText('连接错误: ' + e.message);
        }
        this.animating = false;
    }

    _flashSprite(sprite, color) {
        if (!sprite) return;
        sprite.setTint(color);
        this.time.delayedCall(200, () => sprite.clearTint());
    }

    _clearButtons() {
        this.children.list.filter(c =>
            c.y > 430 && c.y < 470 && c !== this.logText
        ).forEach(c => c.destroy());
    }
}

// --- Phaser Config ---
const config = {
    type: Phaser.AUTO,
    width: GAME_W,
    height: GAME_H,
    parent: 'game-container',
    backgroundColor: '#1a1a2e',
    pixelArt: true,
    scene: [BootScene, MenuScene, BattleSelectScene, BattleScene],
};

const game = new Phaser.Game(config);

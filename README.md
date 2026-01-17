# 🎮 Emoji Shooter - Ultimate Edition

A fast-paced, arcade-style clicking game where you shoot down falling emojis to rack up points before time runs out!

## 🎯 Gameplay

Click on falling emojis to eliminate them and score points. Each emoji has different point values—common emojis are worth 1 point, while rare ones like the party emoji can be worth up to 10 points! 

The game gets progressively harder as time passes, with emojis spawning faster and moving more erratically. Survive for 60 seconds and don't let more than 10 emojis escape!

## ✨ Features

- **Dynamic Difficulty Scaling** - Emojis spawn faster and move quicker as the game progresses (up to 3x difficulty multiplier)
- **Combo System** - Click multiple emojis within 1.5 seconds to build a combo multiplier and earn bonus points
- **Weighted Emoji Spawning** - Rarer, higher-point emojis spawn less frequently, rewarding skillful play
- **Particle Effects** - Satisfying visual feedback with burst particles and animated score popups
- **Glow Effects & Badges** - Each emoji has a glowing aura and point value badge
- **Score Tracking** - Track your best combo, final score, and escaped emojis

## 🕹️ How to Play

**Controls:**
- Click on emojis to shoot them down
- Try to build long combos for bonus points
- Don't let more than 10 emojis escape!

**Emoji Point Values:**
| Emoji | Points | Rarity |
|-------|--------|--------|
| 😂 Laugh | 1 | Common |
| 😊 Smile | 1 | Common |
| 😎 Cool | 2 | Uncommon |
| 😠 Angry | 3 | Rare |
| 😲 Shocked | 5 | Very Rare |
| 🎉 Party | 10 | Ultra Rare |

## 📋 Requirements

- Python 3.7+
- Pygame

## 🚀 Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/emoji-shooter.git
cd emoji-shooter
```

2. Install dependencies:
```bash
pip install pygame
```

3. Run the game:
```bash
python emoji_shooter.py
```

## 🎨 Game Elements

- **Score** - Displayed in the top-left, increases with each emoji clicked
- **Timer** - Counts down from 60 seconds (top-right, turns red when under 10s)
- **Combo Counter** - Shows your current combo multiplier in the center
- **Difficulty Indicator** - Shows how much harder the game has gotten
- **Escaped Counter** - Shows how many emojis have escaped (game over at 10)
- **Best Combo Tracker** - Your highest combo achieved in the session

## 🏆 Tips & Strategies

- Click emojis quickly to build combos—you have 1.5 seconds between clicks
- Focus on rare emojis (party, shocked) for big point bursts
- Watch the difficulty multiplier and adapt your clicking speed
- The combo bonus stacks with the emoji's base points, so fast clicking is rewarded!

## 📝 License

Open source - feel free to modify and improve!

---

**Made with Pygame** 🐍✨
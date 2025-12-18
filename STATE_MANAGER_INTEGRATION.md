# State Manager Integration Guide

This guide shows how to integrate the new state management system into the tutorial notebooks.

## Overview

The state manager provides persistent storage for:
- Player progress (XP, level, achievements)
- Episode completion tracking
- Quiz scores
- Overall progress

## Basic Integration

### At the Start of Each Notebook

Add this to the first code cell (after imports):

```python
# Import state manager
import sys
sys.path.insert(0, '../src')
from state_manager import initialize_episode

# Initialize episode state
EPISODE_NUMBER = 1  # Change for each episode
state_manager, achievements_unlocked, experience_points, level = initialize_episode(EPISODE_NUMBER)

# Display current progress
print(f"📊 Current Progress: Level {level}, {experience_points} XP")
print(f"🏆 Achievements: {len(achievements_unlocked)}")
```

### During the Episode

#### Unlocking Achievements
```python
# When learner completes a challenge
state_manager.add_achievement("Environment Explorer")
achievements_unlocked.append("Environment Explorer")  # For local tracking
```

#### Awarding XP
```python
# When learner completes a section
state_manager.add_xp(100)
experience_points += 100  # For local tracking
```

#### Saving Quiz Scores
```python
# After quiz completion
quiz_score = 8  # out of 10
state_manager.save_quiz_score(EPISODE_NUMBER, quiz_score, 10)
```

### At the End of Each Notebook

```python
# Mark episode as complete and award final XP
final_xp_reward = 650  # Varies by episode
state_manager.complete_episode(EPISODE_NUMBER, xp_reward=final_xp_reward)

# Display final progress
print("\n" + "="*60)
print(state_manager.get_progress_summary())
print("="*60)
```

## Complete Example: Episode 1

```python
# ============================================================
# EPISODE 1: INITIALIZATION
# ============================================================

import sys
sys.path.insert(0, '../src')
from state_manager import initialize_episode

# Initialize
EPISODE_NUMBER = 1
EPISODE_TITLE = "Maya's Digital Kitchen Setup"
TOTAL_XP_AVAILABLE = 650

state_manager, achievements_unlocked, experience_points, level = initialize_episode(EPISODE_NUMBER)

print(f"🎮 Episode {EPISODE_NUMBER}: {EPISODE_TITLE}")
print(f"📊 Current Level: {level}")
print(f"⭐ Current XP: {experience_points}")
print(f"🏆 Achievements Unlocked: {len(achievements_unlocked)}")

# ============================================================
# DURING EPISODE: UNLOCK ACHIEVEMENTS
# ============================================================

# After completing environment setup
state_manager.add_achievement("Environment Explorer")
achievements_unlocked.append("Environment Explorer")

# After running first Python code
state_manager.add_achievement("Python Apprentice")
achievements_unlocked.append("Python Apprentice")
state_manager.add_xp(100)
experience_points += 100

# After creating FoodTruck class
state_manager.add_achievement("Food Truck Founder")
achievements_unlocked.append("Food Truck Founder")
state_manager.add_xp(300)
experience_points += 300

# ============================================================
# QUIZ SECTION
# ============================================================

# After quiz
quiz_score = 3  # Example: 3 out of 3 correct
max_score = 3
state_manager.save_quiz_score(EPISODE_NUMBER, quiz_score, max_score)

if quiz_score == max_score:
    state_manager.add_xp(150)
    experience_points += 150

# ============================================================
# EPISODE COMPLETION
# ============================================================

# Calculate remaining XP
remaining_xp = TOTAL_XP_AVAILABLE - (experience_points - state_manager.state['experience_points'])

# Complete episode
state_manager.complete_episode(EPISODE_NUMBER, xp_reward=remaining_xp)

# Display final summary
print("\n" + "="*60)
print("🎉 EPISODE COMPLETE! 🎉")
print("="*60)
print(state_manager.get_progress_summary())
print("="*60)
print(f"\n📚 Next Episode: Episode {EPISODE_NUMBER + 1}")
```

## Episode-Specific XP Rewards

Based on the project log, here are the XP rewards per episode:

| Episode | XP Award | Achievements |
|---------|----------|--------------|
| 1       | 650      | 5            |
| 2       | 800      | 3            |
| 3       | 900      | 2            |
| 4       | 1,500    | 6            |
| 5       | 1,750    | 5            |
| 6       | 2,000    | 4            |
| 7       | 1,600    | 3            |
| 8       | 2,500    | 4            |
| 9       | 3,000    | 5            |
| 10      | 5,000    | 4            |
| 11      | 300      | 1            |

## Advanced Features

### Checking Episode Completion
```python
if EPISODE_NUMBER in state_manager.state['episodes_completed']:
    print("✅ You've already completed this episode!")
    print("Running again will not award duplicate XP.")
```

### Progress Percentage
```python
completion_pct = len(state_manager.state['episodes_completed']) / 11 * 100
print(f"📊 Overall Progress: {completion_pct:.1f}%")
```

### Achievement Checking
```python
if "Python Apprentice" not in achievements_unlocked:
    state_manager.add_achievement("Python Apprentice")
    achievements_unlocked.append("Python Apprentice")
```

### Manual State Viewing
```python
# View raw state
import json
print(json.dumps(state_manager.state, indent=2))
```

### Resetting Progress (for testing)
```python
# Only use during development/testing
state_manager.reset_state()  # Will prompt for confirmation
```

## File Locations

- **State Manager Code:** `code-cuisine-tutorial/src/state_manager.py`
- **State Data:** `code-cuisine-tutorial/data/player_state.json`
- **Integration:** Each episode notebook

## Troubleshooting

### ImportError: No module named 'state_manager'
**Solution:** Make sure `sys.path.insert(0, '../src')` is before the import

### FileNotFoundError when saving state
**Solution:** The state manager auto-creates directories. Check file permissions.

### State not persisting between sessions
**Solution:** Ensure `save_state()` is being called. It's automatic with methods like `add_achievement()`, `add_xp()`, etc.

### Duplicate XP awards
**Solution:** Check if episode is already in `episodes_completed` before awarding completion XP

## Best Practices

1. **Always initialize at episode start** - Use `initialize_episode()`
2. **Award incremental XP** - Don't wait until the end
3. **Save quiz scores** - Track learner performance
4. **Use descriptive achievement names** - Make them meaningful
5. **Display progress** - Show learners their advancement
6. **Handle re-runs gracefully** - Don't award duplicate XP for completed episodes

## Migration from Old System

### Old Code (No Persistence)
```python
# Episode 1 - Old way
achievements_unlocked = []
experience_points = 100
current_level = 1

# Later...
achievements_unlocked.append("Python Apprentice")
experience_points += 100
```

### New Code (With Persistence)
```python
# Episode 1 - New way
state_manager, achievements_unlocked, experience_points, level = initialize_episode(1)

# Later...
state_manager.add_achievement("Python Apprentice")
achievements_unlocked.append("Python Apprentice")  # Keep local for display
state_manager.add_xp(100)
experience_points += 100  # Keep local for display
```

The key difference: now everything is saved to `player_state.json` automatically!

## Testing Integration

Test file: `test_state_integration.py`

```python
import sys
sys.path.insert(0, 'code-cuisine-tutorial/src')
from state_manager import StateManager

# Test basic flow
sm = StateManager()
sm.add_achievement("Test Achievement")
sm.add_xp(500)
sm.complete_episode(1, xp_reward=150)
print(sm.get_progress_summary())

# Verify persistence
sm2 = StateManager()  # Load from file
assert "Test Achievement" in sm2.state['achievements_unlocked']
assert sm2.state['experience_points'] == 650
print("✅ State persistence test passed!")
```

---

**Next Steps:** 
- Integrate state manager into Episode 1
- Test full episode flow
- Replicate for remaining episodes
- Document in each notebook's markdown

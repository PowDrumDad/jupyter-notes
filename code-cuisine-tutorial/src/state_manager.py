"""
State Management System for Code & Cuisine Tutorial Series
Handles persistence of player progress, XP, achievements, and episode completion.
"""

import json
from pathlib import Path
from typing import Dict, List, Any
from datetime import datetime


class StateManager:
    """Manages persistent state across tutorial episodes."""
    
    def __init__(self, state_file: str = None):
        """
        Initialize the state manager.
        
        Args:
            state_file: Path to state JSON file. If None, uses default location.
        """
        if state_file is None:
            # Default to data/player_state.json relative to project root
            self.state_file = Path(__file__).parent.parent / 'data' / 'player_state.json'
        else:
            self.state_file = Path(state_file)
        
        self.state = self.load_state()
    
    def load_state(self) -> Dict[str, Any]:
        """
        Load state from JSON file. Creates default state if file doesn't exist.
        
        Returns:
            Dictionary containing player state
        """
        if self.state_file.exists():
            try:
                with open(self.state_file, 'r', encoding='utf-8') as f:
                    state = json.load(f)
                print(f"✅ Loaded progress: Level {state.get('level', 1)}, {state.get('experience_points', 0)} XP")
                return state
            except (json.JSONDecodeError, IOError) as e:
                print(f"⚠️ Error loading state file: {e}. Creating new state.")
                return self._create_default_state()
        else:
            print("🆕 Starting new adventure! Welcome to Code & Cuisine!")
            return self._create_default_state()
    
    def _create_default_state(self) -> Dict[str, Any]:
        """Create default player state for new players."""
        return {
            'player_name': 'Maya Rodriguez',
            'food_truck_name': 'Rolling Feast',
            'experience_points': 0,
            'level': 1,
            'achievements_unlocked': [],
            'episodes_completed': [],
            'current_episode': 1,
            'quiz_scores': {},
            'total_episodes': 11,
            'started_date': datetime.now().isoformat(),
            'last_updated': datetime.now().isoformat()
        }
    
    def save_state(self) -> None:
        """Save current state to JSON file."""
        # Update timestamp
        self.state['last_updated'] = datetime.now().isoformat()
        
        # Ensure directory exists
        self.state_file.parent.mkdir(parents=True, exist_ok=True)
        
        try:
            with open(self.state_file, 'w', encoding='utf-8') as f:
                json.dump(self.state, f, indent=2, ensure_ascii=False)
            print(f"💾 Progress saved! Level {self.state['level']}, {self.state['experience_points']} XP")
        except IOError as e:
            print(f"❌ Error saving state: {e}")
    
    def add_achievement(self, achievement: str) -> None:
        """
        Add an achievement if not already unlocked.
        
        Args:
            achievement: Name of achievement to unlock
        """
        if achievement not in self.state['achievements_unlocked']:
            self.state['achievements_unlocked'].append(achievement)
            print(f"🏆 ACHIEVEMENT UNLOCKED: {achievement}")
            self.save_state()
    
    def add_xp(self, points: int) -> None:
        """
        Add experience points and check for level up.
        
        Args:
            points: XP points to add
        """
        old_xp = self.state['experience_points']
        self.state['experience_points'] += points
        print(f"⭐ +{points} XP! (Total: {self.state['experience_points']})")
        
        # Check for level up (every 1000 XP)
        old_level = self.state['level']
        new_level = 1 + (self.state['experience_points'] // 1000)
        
        if new_level > old_level:
            self.state['level'] = new_level
            print(f"🎉 LEVEL UP! You are now Level {new_level}!")
        
        self.save_state()
    
    def complete_episode(self, episode_number: int, xp_reward: int = 0) -> None:
        """
        Mark an episode as completed.
        
        Args:
            episode_number: Episode number (1-11)
            xp_reward: XP reward for completing episode
        """
        if episode_number not in self.state['episodes_completed']:
            self.state['episodes_completed'].append(episode_number)
            self.state['episodes_completed'].sort()
            print(f"✅ Episode {episode_number} completed!")
            
            # Update current episode
            if episode_number < self.state['total_episodes']:
                self.state['current_episode'] = episode_number + 1
            
            if xp_reward > 0:
                self.add_xp(xp_reward)
            else:
                self.save_state()
    
    def save_quiz_score(self, episode_number: int, score: int, max_score: int) -> None:
        """
        Save quiz score for an episode.
        
        Args:
            episode_number: Episode number
            score: Points scored
            max_score: Maximum possible points
        """
        percentage = (score / max_score * 100) if max_score > 0 else 0
        self.state['quiz_scores'][f'episode_{episode_number}'] = {
            'score': score,
            'max_score': max_score,
            'percentage': round(percentage, 1),
            'date': datetime.now().isoformat()
        }
        print(f"📝 Quiz score saved: {score}/{max_score} ({percentage:.1f}%)")
        self.save_state()
    
    def get_progress_summary(self) -> str:
        """Get a formatted summary of player progress."""
        completion_pct = len(self.state['episodes_completed']) / self.state['total_episodes'] * 100
        
        summary = f"""
╔════════════════════════════════════════════════════╗
║        CODE & CUISINE - PROGRESS SUMMARY           ║
╚════════════════════════════════════════════════════╝

👤 Player: {self.state['player_name']}
🚚 Food Truck: {self.state['food_truck_name']}

📊 PROGRESS:
   Level: {self.state['level']}
   Experience: {self.state['experience_points']} XP
   Episodes Completed: {len(self.state['episodes_completed'])}/{self.state['total_episodes']} ({completion_pct:.0f}%)
   Current Episode: {self.state['current_episode']}

🏆 ACHIEVEMENTS: {len(self.state['achievements_unlocked'])} unlocked
   {', '.join(self.state['achievements_unlocked'][:5])}
   {'...' if len(self.state['achievements_unlocked']) > 5 else ''}

📅 Started: {self.state['started_date'][:10]}
📅 Last Updated: {self.state['last_updated'][:10]}
"""
        return summary
    
    def get_state(self) -> Dict[str, Any]:
        """Get the current state dictionary."""
        return self.state.copy()
    
    def reset_state(self) -> None:
        """Reset to default state (use with caution!)."""
        confirm = input("⚠️ Are you sure you want to reset all progress? (yes/no): ")
        if confirm.lower() == 'yes':
            self.state = self._create_default_state()
            self.save_state()
            print("🔄 State reset to beginning.")
        else:
            print("❌ Reset cancelled.")


# Convenience functions for use in notebooks
def load_player_state(state_file: str = None) -> StateManager:
    """
    Convenience function to load state in notebooks.
    
    Args:
        state_file: Optional custom state file path
        
    Returns:
        StateManager instance
    """
    return StateManager(state_file)


def initialize_episode(episode_number: int, state_manager: StateManager = None) -> tuple:
    """
    Initialize episode with state management.
    
    Args:
        episode_number: Current episode number
        state_manager: Existing StateManager or None to create new
        
    Returns:
        Tuple of (state_manager, achievements_list, xp_points, level)
    """
    if state_manager is None:
        state_manager = StateManager()
    
    state = state_manager.get_state()
    
    return (
        state_manager,
        state['achievements_unlocked'].copy(),
        state['experience_points'],
        state['level']
    )

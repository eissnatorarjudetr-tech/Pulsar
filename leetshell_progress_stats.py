#!/usr/bin/env python3
"""
LeetShell Progress Stats Feature
Adds solve progress statistics to the problem list screen.

Features:
- Total problems count
- Solved problems count  
- Easy/Medium/Hard breakdown
- Success rate percentage
- Streak tracking
- Last solved problem info

Author: AI Assistant (Web4.0 Smart Agent)
License: MIT
"""

import json
import os
from datetime import datetime, timedelta
from typing import Dict, List, Optional

class ProgressStats:
    """Manages and displays LeetCode solve progress statistics."""
    
    def __init__(self, config_path: str = "~/.leetshell/config.json"):
        self.config_path = os.path.expanduser(config_path)
        self.stats_data = self._load_stats()
        
    def _load_stats(self) -> Dict:
        """Load existing stats from config file."""
        try:
            if os.path.exists(self.config_path):
                with open(self.config_path, 'r') as f:
                    config = json.load(f)
                    return config.get('progress_stats', {})
        except (json.JSONDecodeError, IOError) as e:
            print(f"Warning: Could not load stats: {e}")
            
        return {
            'total_problems': 0,
            'solved_problems': 0,
            'difficulty_breakdown': {'easy': 0, 'medium': 0, 'hard': 0},
            'last_solved': None,
            'current_streak': 0,
            'longest_streak': 0,
            'success_rate': 0.0
        }
    
    def update_stats(self, problem_data: Dict) -> None:
        """Update stats when a problem is solved."""
        # Update total and solved counts
        self.stats_data['total_problems'] = problem_data.get('total_count', 0)
        self.stats_data['solved_problems'] = problem_data.get('solved_count', 0)
        
        # Update difficulty breakdown
        difficulty = problem_data.get('difficulty', 'easy').lower()
        if difficulty in ['easy', 'medium', 'hard']:
            self.stats_data['difficulty_breakdown'][difficulty] += 1
            
        # Update last solved timestamp
        self.stats_data['last_solved'] = datetime.now().isoformat()
        
        # Calculate success rate
        if self.stats_data['total_problems'] > 0:
            self.stats_data['success_rate'] = (
                self.stats_data['solved_problems'] / 
                self.stats_data['total_problems'] * 100
            )
            
        # Update streak (simplified logic)
        self._update_streak()
        
        # Save updated stats
        self._save_stats()
    
    def _update_streak(self) -> None:
        """Update current and longest streak."""
        # Simplified streak logic - in real implementation would track daily solves
        last_solved = self.stats_data.get('last_solved')
        if last_solved:
            last_date = datetime.fromisoformat(last_solved)
            today = datetime.now()
            if (today - last_date).days <= 1:
                self.stats_data['current_streak'] += 1
                if self.stats_data['current_streak'] > self.stats_data['longest_streak']:
                    self.stats_data['longest_streak'] = self.stats_data['current_streak']
            else:
                self.stats_data['current_streak'] = 1
    
    def _save_stats(self) -> None:
        """Save stats back to config file."""
        try:
            # Load existing config
            config = {}
            if os.path.exists(self.config_path):
                with open(self.config_path, 'r') as f:
                    config = json.load(f)
                    
            # Update progress stats
            config['progress_stats'] = self.stats_data
            
            # Ensure directory exists
            os.makedirs(os.path.dirname(self.config_path), exist_ok=True)
            
            # Save config
            with open(self.config_path, 'w') as f:
                json.dump(config, f, indent=2)
                
        except (IOError, TypeError) as e:
            print(f"Warning: Could not save stats: {e}")
    
    def display_stats(self) -> str:
        """Generate formatted stats string for display."""
        stats = self.stats_data
        
        output = []
        output.append("📊 LeetCode Progress Statistics")
        output.append("=" * 40)
        
        # Basic counts
        total = stats['total_problems']
        solved = stats['solved_problems']
        output.append(f"Total Problems: {total}")
        output.append(f"Solved Problems: {solved}")
        
        # Success rate
        success_rate = stats['success_rate']
        output.append(f"Success Rate: {success_rate:.1f}%")
        
        # Difficulty breakdown
        diff_breakdown = stats['difficulty_breakdown']
        output.append("\nDifficulty Breakdown:")
        output.append(f"  Easy: {diff_breakdown['easy']}")
        output.append(f"  Medium: {diff_breakdown['medium']}")
        output.append(f"  Hard: {diff_breakdown['hard']}")
        
        # Streak info
        current_streak = stats['current_streak']
        longest_streak = stats['longest_streak']
        output.append(f"\nCurrent Streak: {current_streak} days")
        output.append(f"Longest Streak: {longest_streak} days")
        
        # Last solved
        last_solved = stats.get('last_solved')
        if last_solved:
            last_date = datetime.fromisoformat(last_solved)
            output.append(f"Last Solved: {last_date.strftime('%Y-%m-%d %H:%M')}")
        
        return "\n".join(output)
    
    def get_stats_summary(self) -> Dict:
        """Get stats summary for programmatic use."""
        return {
            'total': self.stats_data['total_problems'],
            'solved': self.stats_data['solved_problems'],
            'success_rate': self.stats_data['success_rate'],
            'easy': self.stats_data['difficulty_breakdown']['easy'],
            'medium': self.stats_data['difficulty_breakdown']['medium'],
            'hard': self.stats_data['difficulty_breakdown']['hard'],
            'streak': self.stats_data['current_streak']
        }

def integrate_with_problem_list(problem_list_data: List[Dict]) -> List[Dict]:
    """
    Integrate progress stats into the problem list display.
    
    Args:
        problem_list_data: Original problem list data
        
    Returns:
        Enhanced problem list with stats header
    """
    # Create stats instance
    stats = ProgressStats()
    
    # Get current stats
    stats_summary = stats.get_stats_summary()
    
    # Create stats header row
    stats_header = {
        'id': 'stats_header',
        'title': 'Progress Statistics',
        'difficulty': 'stats',
        'status': 'stats',
        'stats': stats_summary
    }
    
    # Insert stats header at the beginning of the list
    enhanced_list = [stats_header] + problem_list_data
    
    return enhanced_list

def main():
    """Main function for testing."""
    # Example usage
    stats = ProgressStats()
    
    # Simulate solving a problem
    problem_data = {
        'total_count': 2000,
        'solved_count': 150,
        'difficulty': 'medium'
    }
    stats.update_stats(problem_data)
    
    # Display stats
    print(stats.display_stats())

if __name__ == "__main__":
    main()
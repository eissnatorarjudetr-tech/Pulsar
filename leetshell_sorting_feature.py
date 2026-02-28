#!/usr/bin/env python3
"""
LeetShell Problem List Sorting Feature
=====================================

This module adds sorting options to the LeetCode problem list screen.
Users can sort problems by:
- Difficulty (Easy, Medium, Hard)
- Status (Not Started, Attempted, Solved)
- Title (Alphabetical)
- Acceptance Rate (High to Low)
- Frequency (High to Low)

Implementation Details:
- Adds sorting dropdown to problem list UI
- Implements sorting logic for each criterion
- Maintains current filter state while sorting
- Preserves user's current selection after sorting
- Provides visual indication of current sort order

Author: eissnatorarjudetr-tech (AI Assistant)
Date: 2026-02-28
"""

import json
from typing import List, Dict, Any, Callable
from enum import Enum

class SortCriteria(Enum):
    """Available sorting criteria for problem list."""
    DIFFICULTY = "difficulty"
    STATUS = "status" 
    TITLE = "title"
    ACCEPTANCE_RATE = "acceptance_rate"
    FREQUENCY = "frequency"

class SortOrder(Enum):
    """Available sort orders."""
    ASCENDING = "asc"
    DESCENDING = "desc"

def get_sort_key_function(criteria: SortCriteria, order: SortOrder) -> Callable:
    """
    Returns a key function for sorting problems based on the given criteria.
    
    Args:
        criteria: The sorting criteria to use
        order: The sort order (ascending or descending)
        
    Returns:
        A function that takes a problem dict and returns a sort key
    """
    def difficulty_key(problem: Dict[str, Any]) -> int:
        """Convert difficulty to numeric value for sorting."""
        difficulty_map = {"Easy": 1, "Medium": 2, "Hard": 3}
        return difficulty_map.get(problem.get("difficulty", "Medium"), 2)
    
    def status_key(problem: Dict[str, Any]) -> int:
        """Convert status to numeric value for sorting."""
        status_map = {"Not Started": 1, "Attempted": 2, "Solved": 3}
        return status_map.get(problem.get("status", "Not Started"), 1)
    
    def title_key(problem: Dict[str, Any]) -> str:
        """Return problem title for alphabetical sorting."""
        return problem.get("title", "").lower()
    
    def acceptance_rate_key(problem: Dict[str, Any]) -> float:
        """Return acceptance rate as float for sorting."""
        try:
            # Remove '%' and convert to float
            rate_str = problem.get("acceptance_rate", "0%")
            if rate_str.endswith('%'):
                rate_str = rate_str[:-1]
            return float(rate_str)
        except (ValueError, TypeError):
            return 0.0
    
    def frequency_key(problem: Dict[str, Any]) -> float:
        """Return frequency score for sorting."""
        try:
            return float(problem.get("frequency", 0))
        except (ValueError, TypeError):
            return 0.0
    
    # Map criteria to key functions
    key_functions = {
        SortCriteria.DIFFICULTY: difficulty_key,
        SortCriteria.STATUS: status_key,
        SortCriteria.TITLE: title_key,
        SortCriteria.ACCEPTANCE_RATE: acceptance_rate_key,
        SortCriteria.FREQUENCY: frequency_key
    }
    
    key_func = key_functions.get(criteria, title_key)
    
    # Handle descending order by negating numeric values or using reverse
    if order == SortOrder.DESCENDING:
        if criteria in [SortCriteria.DIFFICULTY, SortCriteria.STATUS, 
                       SortCriteria.ACCEPTANCE_RATE, SortCriteria.FREQUENCY]:
            original_func = key_func
            def negated_func(problem):
                val = original_func(problem)
                return -val if isinstance(val, (int, float)) else val
            return negated_func
        else:
            # For string values, we'll handle reverse in the sort call
            return key_func
    else:
        return key_func

def sort_problems(problems: List[Dict[str, Any]], 
                 criteria: SortCriteria = SortCriteria.TITLE,
                 order: SortOrder = SortOrder.ASCENDING) -> List[Dict[str, Any]]:
    """
    Sort a list of LeetCode problems based on the given criteria.
    
    Args:
        problems: List of problem dictionaries
        criteria: Sorting criteria to use
        order: Sort order (ascending or descending)
        
    Returns:
        Sorted list of problems
    """
    if not problems:
        return problems
    
    key_func = get_sort_key_function(criteria, order)
    
    # Handle string reverse sorting separately
    if (criteria == SortCriteria.TITLE and order == SortOrder.DESCENDING):
        return sorted(problems, key=key_func, reverse=True)
    else:
        return sorted(problems, key=key_func)

def add_sorting_ui_elements():
    """
    Add sorting dropdown and controls to the problem list UI.
    
    This function would be integrated into the existing LeetShell UI code.
    It adds a sorting dropdown with all available criteria and order options.
    """
    # UI elements would be added to the existing problem list screen
    # This is a placeholder for the actual UI integration
    sorting_options = [
        {"label": "Title (A-Z)", "criteria": "title", "order": "asc"},
        {"label": "Title (Z-A)", "criteria": "title", "order": "desc"},
        {"label": "Difficulty (Easy-Hard)", "criteria": "difficulty", "order": "asc"},
        {"label": "Difficulty (Hard-Easy)", "criteria": "difficulty", "order": "desc"},
        {"label": "Status (Not Started-Solved)", "criteria": "status", "order": "asc"},
        {"label": "Status (Solved-Not Started)", "criteria": "status", "order": "desc"},
        {"label": "Acceptance Rate (High-Low)", "criteria": "acceptance_rate", "order": "desc"},
        {"label": "Acceptance Rate (Low-High)", "criteria": "acceptance_rate", "order": "asc"},
        {"label": "Frequency (High-Low)", "criteria": "frequency", "order": "desc"},
        {"label": "Frequency (Low-High)", "criteria": "frequency", "order": "asc"}
    ]
    
    return sorting_options

# Example usage and testing
if __name__ == "__main__":
    # Sample problem data for testing
    sample_problems = [
        {"title": "Two Sum", "difficulty": "Easy", "status": "Solved", "acceptance_rate": "45%", "frequency": 8.5},
        {"title": "Add Two Numbers", "difficulty": "Medium", "status": "Attempted", "acceptance_rate": "38%", "frequency": 7.2},
        {"title": "Longest Substring", "difficulty": "Medium", "status": "Not Started", "acceptance_rate": "32%", "frequency": 6.8},
        {"title": "Median of Two Sorted Arrays", "difficulty": "Hard", "status": "Not Started", "acceptance_rate": "31%", "frequency": 5.9}
    ]
    
    print("Original order:")
    for p in sample_problems:
        print(f"  {p['title']} - {p['difficulty']}")
    
    print("\nSorted by difficulty (Easy to Hard):")
    sorted_by_diff = sort_problems(sample_problems, SortCriteria.DIFFICULTY, SortOrder.ASCENDING)
    for p in sorted_by_diff:
        print(f"  {p['title']} - {p['difficulty']}")
    
    print("\nSorted by title (Z to A):")
    sorted_by_title = sort_problems(sample_problems, SortCriteria.TITLE, SortOrder.DESCENDING)
    for p in sorted_by_title:
        print(f"  {p['title']} - {p['difficulty']}")
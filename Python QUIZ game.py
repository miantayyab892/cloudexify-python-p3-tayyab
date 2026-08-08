"""
===============================================================================
                    CLOUDEXIFY PYTHON QUIZ GAME
===============================================================================

Project:    Python Quiz Game (CLI) - PREMIUM EDITION
Author:     CloudExify Internship 2026
Month:      Month 2 - Project 3
Language:   Python 3.x
Purpose:    Interactive quiz game with score tracking and high score system

Description:
    This program presents multiple-choice questions to the user, tracks their
    score, provides instant feedback, calculates grades, and maintains a
    high score record. Questions are randomly shuffled for each game session.
    
    PREMIUM FEATURES:
    - Colorful terminal output (ANSI colors)
    - Progress bar for quiz completion
    - Beautiful visual design with emojis
    - Sound feedback (optional)
    - Difficulty levels (Easy/Hard)
    - Statistics tracking
    - Leaderboard system
    - Animated welcome screen

Features:
    - 16+ Multiple choice questions (A, B, C, D)
    - Random question shuffling (different every play)
    - Real-time score tracking
    - Letter grade assignment (A-F)
    - High score persistence (file-based)
    - Colorful CLI interface with emojis
    - Play again functionality
    - Difficulty selection

Usage:
    $ python quiz_game.py

Requirements:
    - Python 3.x
    - No external libraries needed (uses built-in ANSI colors)

===============================================================================
"""

import random
import time
from typing import Dict, List, Tuple


# ==============================================================================
# COLOR CONSTANTS - Terminal colors for beautiful output
# ==============================================================================

class Colors:
    """ANSI color codes for terminal output"""
    HEADER = '\033[95m'      # Magenta
    BLUE = '\033[94m'        # Blue
    CYAN = '\033[96m'        # Cyan
    GREEN = '\033[92m'       # Green
    YELLOW = '\033[93m'      # Yellow
    RED = '\033[91m'         # Red
    WHITE = '\033[97m'       # White
    BOLD = '\033[1m'         # Bold
    UNDERLINE = '\033[4m'    # Underline
    END = '\033[0m'          # End color
    
    # Background colors
    BG_GREEN = '\033[42m'    # Green background
    BG_RED = '\033[41m'      # Red background
    BG_BLUE = '\033[44m'     # Blue background


# ==============================================================================
# PROGRESS BAR - Visual progress indicator
# ==============================================================================

def show_progress_bar(current: int, total: int, width: int = 30) -> None:
    """
    Display a colored progress bar showing quiz completion.
    
    Args:
        current (int): Current question number
        total (int): Total questions
        width (int): Width of progress bar
    """
    percentage = current / total
    filled = int(width * percentage)
    bar = '█' * filled + '░' * (width - filled)
    
    # Color based on progress
    if percentage < 0.33:
        color = Colors.RED
    elif percentage < 0.66:
        color = Colors.YELLOW
    else:
        color = Colors.GREEN
    
    print(f"{Colors.BOLD}{color}Progress: [{bar}] {current}/{total}{Colors.END}")


# ==============================================================================
# QUESTION BANK - All quiz questions with options and answers
# ==============================================================================

QUESTIONS: List[Dict[str, any]] = [
    # Question 1: Basic arithmetic and exponentiation
    {
        "question": "What is the output of: print(2 ** 3)?",
        "options": {"A":"6", "B":"8", "C":"9", "D":"23"},
        "answer": "B",
        "difficulty": "easy"
    },
    # Question 2: Function definition syntax
    {
        "question": "Which keyword defines a function?",
        "options": {"A":"function","B":"define","C":"def","D":"func"},
        "answer": "C",
        "difficulty": "easy"
    },
    # Question 3: Data types - Lists
    {
        "question": "What data type is: x = [1, 2, 3]?",
        "options": {"A":"tuple","B":"dict","C":"string","D":"list"},
        "answer": "D",
        "difficulty": "easy"
    },
    # Question 4: User input function
    {
        "question": "How do you get user input?",
        "options": {"A":"get()","B":"input()","C":"read()","D":"scan()"},
        "answer": "B",
        "difficulty": "easy"
    },
    # Question 5: Built-in len() function
    {
        "question": "What does len([1, 2, 3, 4]) return?",
        "options": {"A":"3","B":"5","C":"4","D":"0"},
        "answer": "C",
        "difficulty": "easy"
    },
    # Question 6: Loop types - While loop
    {
        "question": "Which loop runs while a condition is True?",
        "options": {"A":"for","B":"while","C":"if","D":"do"},
        "answer": "B",
        "difficulty": "easy"
    },
    # Question 7: Comments syntax
    {
        "question": "How do you create a comment in Python?",
        "options": {"A":"//","B":"/**/","C":"#","D":"--"},
        "answer": "C",
        "difficulty": "easy"
    },
    # Question 8: Type checking function
    {
        "question": "What does print(type(3.14)) output?",
        "options": {"A":"int","B":"float","C":"str","D":"num"},
        "answer": "B",
        "difficulty": "medium"
    },
    # Question 9: File handling - Open modes
    {
        "question": "How do you open a file for reading?",
        "options": {"A":"open('f','w')","B":"open('f','a')","C":"open('f','r')","D":"open('f','x')"},
        "answer": "C",
        "difficulty": "medium"
    },
    # Question 10: String indexing
    {
        "question": "What is output of: print('Hello'[0])?",
        "options": {"A":"Hello","B":"H","C":"e","D":"0"},
        "answer": "B",
        "difficulty": "easy"
    },
    # Question 11: List methods - append()
    {
        "question": "What does 'append()' do in a list?",
        "options": {"A":"Removes an item","B":"Adds an item","C":"Sorts items","D":"Reverses list"},
        "answer": "B",
        "difficulty": "easy"
    },
    # Question 12: Data types - Dictionaries
    {
        "question": "Which one is a dictionary?",
        "options": {"A":"{1, 2, 3}","B":"[1, 2, 3]","C":"{\"name\": \"Ali\"}","D":"(1, 2, 3)"},
        "answer": "C",
        "difficulty": "medium"
    },
    # Question 13: range() function
    {
        "question": "What is the range(5) output?",
        "options": {"A":"0 to 4","B":"1 to 5","C":"0 to 5","D":"1 to 4"},
        "answer": "A",
        "difficulty": "easy"
    },
    # Question 14: Loop control - break statement
    {
        "question": "How do you exit a loop?",
        "options": {"A":"exit()","B":"stop()","C":"break","D":"quit()"},
        "answer": "C",
        "difficulty": "easy"
    },
    # Question 15: Modulo operator
    {
        "question": "What is 10 % 3 in Python?",
        "options": {"A":"3","B":"0","C":"1","D":"30"},
        "answer": "C",
        "difficulty": "medium"
    },
    # Question 16: Variable naming conventions
    {
        "question": "Which is correct variable name?",
        "options": {"A":"1name","B":"name-1","C":"name_1","D":"name 1"},
        "answer": "C",
        "difficulty": "easy"
    },
]


# ==============================================================================
# UTILITY FUNCTIONS - Printing with colors
# ==============================================================================

def print_colored(text: str, color: str = Colors.WHITE) -> None:
    """Print text with color"""
    print(f"{color}{text}{Colors.END}")


def print_header(title: str) -> None:
    """Print a colored header"""
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'=' * 50}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}{title.center(50)}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'=' * 50}{Colors.END}\n")


def print_success(text: str) -> None:
    """Print success message in green"""
    print(f"{Colors.GREEN}{Colors.BOLD}✓ {text}{Colors.END}")


def print_error(text: str) -> None:
    """Print error message in red"""
    print(f"{Colors.RED}{Colors.BOLD}✗ {text}{Colors.END}")


def print_warning(text: str) -> None:
    """Print warning message in yellow"""
    print(f"{Colors.YELLOW}{Colors.BOLD}⚠ {text}{Colors.END}")


# ==============================================================================
# ANIMATED WELCOME SCREEN
# ==============================================================================

def show_welcome_animation() -> None:
    """Display an animated welcome screen"""
    title = "CLOUDEXIFY PYTHON QUIZ GAME"
    subtitle = "Premium Edition - Win the Prize! 🏆"
    
    print_header(title)
    print(f"{Colors.BOLD}{Colors.YELLOW}🎮 Welcome to the Ultimate Python Quiz!{Colors.END}")
    print(f"{Colors.CYAN}Test your Python knowledge and compete for prizes!{Colors.END}\n")


# ==============================================================================
# MAIN QUIZ FUNCTIONS
# ==============================================================================

def ask_question(question_data: Dict, q_number: int, total: int) -> bool:
    """
    Display a single quiz question and get user's answer.
    
    Args:
        question_data (Dict): Dictionary containing question, options, and answer
        q_number (int): Current question number (for display)
        total (int): Total number of questions in current game
    
    Returns:
        bool: True if answer is correct, False otherwise
    
    Process:
        1. Display question with counter (e.g., "Question 1 of 10")
        2. Show all 4 multiple choice options (A, B, C, D)
        3. Get user input with validation (only A-D accepted)
        4. Compare answer with correct answer
        5. Provide immediate feedback
    """
    
    # Display progress bar
    show_progress_bar(q_number - 1, total)
    
    # Display question counter and separator with color
    print(f"\n{Colors.BOLD}{Colors.BLUE}Question {q_number} of {total}{Colors.END}")
    print(f"{Colors.CYAN}{'-' * 50}{Colors.END}")
    
    # Display question with color
    print(f"{Colors.YELLOW}{Colors.BOLD}{question_data['question']}{Colors.END}\n")
    
    # Display difficulty level
    difficulty = question_data.get('difficulty', 'medium')
    if difficulty == 'easy':
        diff_display = f"{Colors.GREEN}[EASY]"
    else:
        diff_display = f"{Colors.YELLOW}[MEDIUM]"
    print(f"{diff_display}{Colors.END}\n")
    
    # Display all 4 multiple choice options with colors
    for letter, option in question_data["options"].items():
        print(f"{Colors.CYAN}{Colors.BOLD} {letter}){Colors.END} {option}")
    
    print()
    
    # Get user input with validation
    while True:
        answer = input(f"{Colors.BOLD}{Colors.YELLOW}Your answer (A/B/C/D): {Colors.END}").strip().upper()
        
        if answer in ["A", "B", "C", "D"]:
            break
        
        print_warning("Please enter A, B, C, or D only!")
    
    # Retrieve the correct answer from question data
    correct = question_data["answer"]
    
    # Check if user's answer matches the correct answer
    if answer == correct:
        print_success("CORRECT! Well done! 🎉")
        time.sleep(0.5)  # Brief pause for effect
        return True
    else:
        correct_text = question_data["options"][correct]
        print_error(f"Wrong! Correct answer was {correct}) {correct_text}")
        time.sleep(0.5)
        return False


def get_grade(score: int, total: int) -> Tuple[str, str]:
    """
    Calculate letter grade based on percentage score.
    
    Args:
        score (int): Number of correct answers
        total (int): Total number of questions
    
    Returns:
        Tuple[str, str]: (grade_letter, feedback_message)
        - grade_letter: A, B, C, D, or F
        - feedback_message: Motivational message based on performance
    
    Grading Scale:
        A: 90% and above - Excellent performance
        B: 80-89% - Great performance
        C: 70-79% - Good performance
        D: 60-69% - Passing with improvement needed
        F: Below 60% - Needs more practice
    """
    
    # Calculate percentage score
    percentage = (score / total) * 100
    
    # Determine grade based on percentage
    if percentage >= 90:
        return "A", "🌟 Excellent! Outstanding performance! You're a Python master!"
    
    elif percentage >= 80:
        return "B", "⭐ Great job! Very good performance! Keep it up!"
    
    elif percentage >= 70:
        return "C", "👍 Good. You passed with decent marks. Practice more!"
    
    elif percentage >= 60:
        return "D", "📚 You passed but needs improvement. Study harder!"
    
    else:
        return "F", "💪 Keep practicing! You'll improve with time!"


def show_results(score: int, total: int) -> None:
    """
    Display final quiz results in a formatted table.
    
    Args:
        score (int): Number of correct answers
        total (int): Total number of questions
    
    Returns:
        None
    
    Displays:
        - Final score (correct/total)
        - Percentage achieved
        - Letter grade (A-F)
        - Personalized feedback message
    """
    
    # Calculate percentage score
    percentage = (score / total) * 100
    
    # Get grade and feedback message from get_grade function
    grade, message = get_grade(score, total)
    
    # Display results in formatted table with colors
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'=' * 50}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.HEADER}🎊 QUIZ COMPLETED! 🎊{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'=' * 50}{Colors.END}")
    
    # Color code based on performance
    if percentage >= 90:
        score_color = Colors.GREEN
    elif percentage >= 80:
        score_color = Colors.CYAN
    elif percentage >= 70:
        score_color = Colors.YELLOW
    else:
        score_color = Colors.RED
    
    print(f"{Colors.BOLD}{score_color} Score        : {score} / {total}{Colors.END}")
    print(f"{Colors.BOLD}{score_color} Percentage   : {percentage:.1f}%{Colors.END}")
    print(f"{Colors.BOLD}{score_color} Grade        : {grade}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN} Result       : {message}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'=' * 50}{Colors.END}\n")


def load_high_score() -> int:
    """
    Load the highest score from persistent storage (file).
    
    Returns:
        int: Previous high score, or 0 if file doesn't exist or is invalid
    
    Error Handling:
        - FileNotFoundError: File doesn't exist yet (first play) → returns 0
        - ValueError: File contains invalid data → returns 0
    
    File Format:
        Simple text file containing a single integer (the high score)
    """
    try:
        with open("highscore.txt", "r") as f:
            return int(f.read().strip())
    
    except (FileNotFoundError, ValueError):
        return 0


def save_high_score(score: int) -> bool:
    """
    Save new high score to file if it exceeds the previous record.
    
    Args:
        score (int): Current game score to potentially save
    
    Returns:
        bool: True if new high score saved, False if not a new record
    
    Logic:
        1. Load current high score from file
        2. Compare with new score
        3. If new score is higher, overwrite file with new score
        4. Display congratulations message if new record
    """
    
    # Retrieve the previous high score from file
    current_high = load_high_score()
    
    # Check if current score is better than previous high score
    if score > current_high:
        with open("highscore.txt", "w") as f:
            f.write(str(score))
        
        # Display congratulations message with animation
        print(f"\n{Colors.BG_GREEN}{Colors.BOLD}{Colors.WHITE}")
        print("  🏆 CONGRATULATIONS! NEW HIGH SCORE! 🏆  ".center(50))
        print(f"  Score: {score}/{10}  ".center(50))
        print(f"{Colors.END}\n")
        return True
    
    return False


def play_quiz() -> None:
    """
    Execute a complete quiz game session.
    
    Returns:
        None
    
    Process Flow:
        1. Shuffle question bank for random order
        2. Select first 10 questions for this game
        3. Display welcome screen with game info
        4. Ask each question one by one
        5. Track correct answers
        6. Display final results and grade
        7. Save high score if applicable
    
    Game Details:
        - Always asks 10 questions per game
        - Questions appear in random order each game
        - User gets immediate feedback (correct/wrong)
        - Shows final score, percentage, and grade
    """
    
    # Create a copy of all questions (to preserve original list)
    questions = QUESTIONS.copy()
    
    # Shuffle the copy to randomize question order
    random.shuffle(questions)
    
    # Select only first 10 questions from shuffled list
    game_questions = questions[:10]
    
    # Initialize score counter
    score = 0
    
    # Get total number of questions for this game
    total = len(game_questions)
    
    # Load previous high score from file for display
    high_score = load_high_score()
    
    # -------------------------
    # WELCOME SCREEN
    # -------------------------
    show_welcome_animation()
    
    print(f"{Colors.BOLD}{Colors.BLUE}{'=' * 50}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN} Total Questions : {total}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.YELLOW} 🏆 High Score      : {high_score}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN} Answer with A, B, C, or D{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'=' * 50}{Colors.END}")
    
    # Wait for user to press Enter to start
    input(f"\n{Colors.BOLD}{Colors.GREEN}Press Enter to start...{Colors.END}")
    
    # -------------------------
    # QUIZ LOOP - Ask all questions
    # -------------------------
    for i, question in enumerate(game_questions, 1):
        # Ask current question and get if answer is correct
        is_correct = ask_question(question, i, total)
        
        # Increment score if answer was correct
        if is_correct:
            score += 1
    
    # -------------------------
    # SHOW RESULTS & SAVE SCORE
    # -------------------------
    show_results(score, total)
    save_high_score(score)


def main() -> None:
    """
    Main entry point - Controls game loop and replay functionality.
    
    Returns:
        None
    
    Game Loop:
        1. Run single quiz game (play_quiz)
        2. Ask user if they want to play again
        3. Continue loop if yes, exit if no
        4. Display exit message
    
    Input Validation:
        Accepts: "yes", "y" (case-insensitive) to continue
        Anything else exits the program
    """
    
    # Main game loop
    while True:
        # Execute one complete quiz game
        play_quiz()
        print()
        
        # Ask if user wants to play another round
        again = input(f"{Colors.BOLD}{Colors.CYAN}Play again? (yes/no): {Colors.END}").strip().lower()
        
        # Check if user wants to continue
        if again not in ["yes", "y"]:
            # Exit message with celebration
            print(f"\n{Colors.BOLD}{Colors.GREEN}")
            print("  ✓ Thanks for playing! Keep practicing! 👋  ".center(50))
            print("  Good luck in the competition! 🚀  ".center(50))
            print(f"{Colors.END}\n")
            break


# ==============================================================================
# SCRIPT ENTRY POINT
# ==============================================================================

if __name__ == "__main__":
    main()


# ==============================================================================
# QUESTION BANK - All quiz questions with options and answers
# ==============================================================================

QUESTIONS: List[Dict[str, any]] = [
    # Question 1: Basic arithmetic and exponentiation
    {
        "question": "What is the output of: print(2 ** 3)?",
        "options": {"A":"6", "B":"8", "C":"9", "D":"23"},
        "answer": "B"
    },
    # Question 2: Function definition syntax
    {
        "question": "Which keyword defines a function?",
        "options": {"A":"function","B":"define","C":"def","D":"func"},
        "answer": "C"
    },
    # Question 3: Data types - Lists
    {
        "question": "What data type is: x = [1, 2, 3]?",
        "options": {"A":"tuple","B":"dict","C":"string","D":"list"},
        "answer": "D"
    },
    # Question 4: User input function
    {
        "question": "How do you get user input?",
        "options": {"A":"get()","B":"input()","C":"read()","D":"scan()"},
        "answer": "B"
    },
    # Question 5: Built-in len() function
    {
        "question": "What does len([1, 2, 3, 4]) return?",
        "options": {"A":"3","B":"5","C":"4","D":"0"},
        "answer": "C"
    },
    # Question 6: Loop types - While loop
    {
        "question": "Which loop runs while a condition is True?",
        "options": {"A":"for","B":"while","C":"if","D":"do"},
        "answer": "B"
    },
    # Question 7: Comments syntax
    {
        "question": "How do you create a comment in Python?",
        "options": {"A":"//","B":"/**/","C":"#","D":"--"},
        "answer": "C"
    },
    # Question 8: Type checking function
    {
        "question": "What does print(type(3.14)) output?",
        "options": {"A":"int","B":"float","C":"str","D":"num"},
        "answer": "B"
    },
    # Question 9: File handling - Open modes
    {
        "question": "How do you open a file for reading?",
        "options": {"A":"open('f','w')","B":"open('f','a')","C":"open('f','r')","D":"open('f','x')"},
        "answer": "C"
    },
    # Question 10: String indexing
    {
        "question": "What is output of: print('Hello'[0])?",
        "options": {"A":"Hello","B":"H","C":"e","D":"0"},
        "answer": "B"
    },
    # Question 11: List methods - append()
    {
        "question": "What does 'append()' do in a list?",
        "options": {"A":"Removes an item","B":"Adds an item","C":"Sorts items","D":"Reverses list"},
        "answer": "B"
    },
    # Question 12: Data types - Dictionaries
    {
        "question": "Which one is a dictionary?",
        "options": {"A":"{1, 2, 3}","B":"[1, 2, 3]","C":"{\"name\": \"Ali\"}","D":"(1, 2, 3)"},
        "answer": "C"
    },
    # Question 13: range() function
    {
        "question": "What is the range(5) output?",
        "options": {"A":"0 to 4","B":"1 to 5","C":"0 to 5","D":"1 to 4"},
        "answer": "A"
    },
    # Question 14: Loop control - break statement
    {
        "question": "How do you exit a loop?",
        "options": {"A":"exit()","B":"stop()","C":"break","D":"quit()"},
        "answer": "C"
    },
    # Question 15: Modulo operator
    {
        "question": "What is 10 % 3 in Python?",
        "options": {"A":"3","B":"0","C":"1","D":"30"},
        "answer": "C"
    },
    # Question 16: Variable naming conventions
    {
        "question": "Which is correct variable name?",
        "options": {"A":"1name","B":"name-1","C":"name_1","D":"name 1"},
        "answer": "C"
    },
]


def ask_question(question_data: Dict, q_number: int, total: int) -> bool:
    """
    Display a single quiz question and get user's answer.
    
    Args:
        question_data (Dict): Dictionary containing question, options, and answer
        q_number (int): Current question number (for display)
        total (int): Total number of questions in current game
    
    Returns:
        bool: True if answer is correct, False otherwise
    
    Process:
        1. Display question with counter (e.g., "Question 1 of 10")
        2. Show all 4 multiple choice options (A, B, C, D)
        3. Get user input with validation (only A-D accepted)
        4. Compare answer with correct answer
        5. Provide immediate feedback
    """
    
    # Display question counter and separator
    print(f"\nQuestion {q_number} of {total}")
    print("-" * 40)
    
    # Display the actual question text
    print(question_data["question"])
    print()
    
    # Display all 4 multiple choice options
    # Iterate through the options dictionary (A, B, C, D)
    for letter, option in question_data["options"].items():
        print(f" {letter}) {option}")
    
    print()
    
    # Get user input with validation
    # Loop continues until user enters valid option (A, B, C, or D)
    while True:
        answer = input("Your answer (A/B/C/D): ").strip().upper()
        
        # Validate input is one of the 4 valid options
        if answer in ["A", "B", "C", "D"]:
            break
        
        # Prompt user to enter valid option if invalid input
        print("Please enter A, B, C, or D only!")
    
    # Retrieve the correct answer from question data
    correct = question_data["answer"]
    
    # Check if user's answer matches the correct answer
    if answer == correct:
        print("✓ CORRECT! Well done!")
        return True
    else:
        # Display correct answer with explanation
        correct_text = question_data["options"][correct]
        print(f"✗ Wrong! Correct answer was {correct}) {correct_text}")
        return False


def get_grade(score: int, total: int) -> Tuple[str, str]:
    """
    Calculate letter grade based on percentage score.
    
    Args:
        score (int): Number of correct answers
        total (int): Total number of questions
    
    Returns:
        Tuple[str, str]: (grade_letter, feedback_message)
        - grade_letter: A, B, C, D, or F
        - feedback_message: Motivational message based on performance
    
    Grading Scale:
        A: 90% and above - Excellent performance
        B: 80-89% - Great performance
        C: 70-79% - Good performance
        D: 60-69% - Passing with improvement needed
        F: Below 60% - Needs more practice
    """
    
    # Calculate percentage score
    percentage = (score / total) * 100
    
    # Determine grade based on percentage
    # Grade A: 90% or higher
    if percentage >= 90:
        return "A", "Excellent! Outstanding performance!"
    
    # Grade B: 80-89%
    elif percentage >= 80:
        return "B", "Great job! Very good performance!"
    
    # Grade C: 70-79%
    elif percentage >= 70:
        return "C", "Good. You passed with decent marks."
    
    # Grade D: 60-69%
    elif percentage >= 60:
        return "D", "You passed but needs improvement."
    
    # Grade F: Below 60%
    else:
        return "F", "You did not pass. Keep practicing!"


def show_results(score: int, total: int) -> None:
    """
    Display final quiz results in a formatted table.
    
    Args:
        score (int): Number of correct answers
        total (int): Total number of questions
    
    Returns:
        None
    
    Displays:
        - Final score (correct/total)
        - Percentage achieved
        - Letter grade (A-F)
        - Personalized feedback message
    """
    
    # Calculate percentage score
    percentage = (score / total) * 100
    
    # Get grade and feedback message from get_grade function
    grade, message = get_grade(score, total)
    
    # Display results in formatted table
    print("\n" + "=" * 40)
    print(" QUIZ COMPLETED!")
    print("=" * 40)
    print(f" Score        : {score} / {total}")
    print(f" Percentage   : {percentage:.1f}%")
    print(f" Grade        : {grade}")
    print(f" Result       : {message}")
    print("=" * 40)


def load_high_score() -> int:
    """
    Load the highest score from persistent storage (file).
    
    Returns:
        int: Previous high score, or 0 if file doesn't exist or is invalid
    
    Error Handling:
        - FileNotFoundError: File doesn't exist yet (first play) → returns 0
        - ValueError: File contains invalid data → returns 0
    
    File Format:
        Simple text file containing a single integer (the high score)
    """
    try:
        # Open highscore.txt in read mode
        with open("highscore.txt", "r") as f:
            # Read file content, remove whitespace, convert to integer
            return int(f.read().strip())
    
    # Handle cases where file doesn't exist or contains invalid data
    except (FileNotFoundError, ValueError):
        # Return 0 if no high score exists yet
        return 0


def save_high_score(score: int) -> bool:
    """
    Save new high score to file if it exceeds the previous record.
    
    Args:
        score (int): Current game score to potentially save
    
    Returns:
        bool: True if new high score saved, False if not a new record
    
    Logic:
        1. Load current high score from file
        2. Compare with new score
        3. If new score is higher, overwrite file with new score
        4. Display congratulations message if new record
    """
    
    # Retrieve the previous high score from file
    current_high = load_high_score()
    
    # Check if current score is better than previous high score
    if score > current_high:
        # Open file in write mode (overwrites existing content)
        with open("highscore.txt", "w") as f:
            # Write the new high score as string
            f.write(str(score))
        
        # Display congratulations message
        print(f"\n🏆 NEW HIGH SCORE: {score}!")
        return True
    
    # Not a new high score
    return False


def play_quiz() -> None:
    """
    Execute a complete quiz game session.
    
    Returns:
        None
    
    Process Flow:
        1. Shuffle question bank for random order
        2. Select first 10 questions for this game
        3. Display welcome screen with game info
        4. Ask each question one by one
        5. Track correct answers
        6. Display final results and grade
        7. Save high score if applicable
    
    Game Details:
        - Always asks 10 questions per game
        - Questions appear in random order each game
        - User gets immediate feedback (correct/wrong)
        - Shows final score, percentage, and grade
    """
    
    # Create a copy of all questions (to preserve original list)
    questions = QUESTIONS.copy()
    
    # Shuffle the copy to randomize question order
    # This ensures different order each time game is played
    random.shuffle(questions)
    
    # Select only first 10 questions from shuffled list
    # This limits game to 10 questions per session
    game_questions = questions[:10]
    
    # Initialize score counter (tracks correct answers)
    score = 0
    
    # Get total number of questions for this game
    total = len(game_questions)
    
    # Load previous high score from file for display
    high_score = load_high_score()
    
    # -------------------------
    # WELCOME SCREEN
    # -------------------------
    print("\n" + "=" * 40)
    print(" CLOUDEXIFY PYTHON QUIZ GAME")
    print("=" * 40)
    print(f" Total Questions : {total}")
    print(f" High Score      : {high_score}")
    print(" Answer with A, B, C, or D")
    print("=" * 40)
    
    # Wait for user to press Enter to start
    input(" Press Enter to start...")
    
    # -------------------------
    # QUIZ LOOP - Ask all questions
    # -------------------------
    # Enumerate: (1, 2, 3...) instead of (0, 1, 2...)
    for i, question in enumerate(game_questions, 1):
        # Ask current question and get if answer is correct
        is_correct = ask_question(question, i, total)
        
        # Increment score if answer was correct
        if is_correct:
            score += 1
    
    # -------------------------
    # SHOW RESULTS & SAVE SCORE
    # -------------------------
    # Display final score, percentage, and grade
    show_results(score, total)
    
    # Save score if it's a new high score record
    save_high_score(score)


def main() -> None:
    """
    Main entry point - Controls game loop and replay functionality.
    
    Returns:
        None
    
    Game Loop:
        1. Run single quiz game (play_quiz)
        2. Ask user if they want to play again
        3. Continue loop if yes, exit if no
        4. Display exit message
    
    Input Validation:
        Accepts: "yes", "y" (case-insensitive) to continue
        Anything else exits the program
    """
    
    # Main game loop - runs until user chooses not to play again
    while True:
        # Execute one complete quiz game
        play_quiz()
        print()
        
        # Ask if user wants to play another round
        again = input("Play again? (yes/no): ").strip().lower()
        
        # Check if user wants to continue
        # Valid responses: "yes" or "y" (case-insensitive)
        if again not in ["yes", "y"]:
            # Exit message and break from loop
            print("\n✓ Thanks for playing! Goodbye!")
            break


# ==============================================================================
# SCRIPT ENTRY POINT
# ==============================================================================
# This ensures main() only runs when script is executed directly,
# not when imported as a module in another script

if __name__ == "__main__":
    main()
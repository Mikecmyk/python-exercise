import random 
import json 
import time 


FILEPATH = "questions.json"
TIME_LIMIT = 15 

# --- HELPER FUNCTIONS ---

def load_questions(filepath):
    """Loads quiz questions from a JSON file."""
    try:
        with open(filepath, 'r') as f:
            data = json.load(f)
            return data
    except FileNotFoundError:
        print(f"Error: The file '{filepath}' was not found. Please create it.")
        return []
    except json.JSONDecodeError:
        print(f"Error: Failed to decode JSON from '{filepath}'. Check file format.")
        return []

def get_category_choice(questions):
    """Allows the user to select a category from the loaded questions."""
    # Find all unique categories
    categories = sorted(list(set(q["category"] for q in questions)))
    
    if not categories:
        print("No categories found in the questions file.")
        return None

    print("\n--- Choose a Category ---")
    print("0) All Categories")
    for i, category in enumerate(categories, 1):
        print(f"{i}) {category}")
    
    while True:
        try:
            choice = input("Enter the number of your choice (0 or 1-{}): ".format(len(categories))).strip()
            choice_int = int(choice)
            
            if choice_int == 0:
                return "All"
            elif 1 <= choice_int <= len(categories):
                return categories[choice_int - 1]
            else:
                raise ValueError
        except ValueError:
            print("Invalid choice. Please enter a number from the list.")

# --- MAIN GAME LOGIC ---

def run_quiz():
    """Main function to run the CLI quiz game."""
    all_questions = load_questions(FILEPATH)

    if not all_questions:
        print("Quiz cannot start without loaded questions. Exiting.")
        return

    # 1. Get Category Choice (Optional Extension)
    selected_category = get_category_choice(all_questions)

    if selected_category == "All":
        questions_for_quiz = all_questions
    elif selected_category:
        questions_for_quiz = [q for q in all_questions if q["category"] == selected_category]
    else:
        # Exit if category selection failed
        return

    if not questions_for_quiz:
        print(f"No questions available in the '{selected_category}' category. Exiting.")
        return
        
    # 2. Setup
    score = 0
    random.shuffle(questions_for_quiz)
    total_questions = len(questions_for_quiz)
    
    print(f"\nStarting the quiz on '{selected_category}'! Total questions: {total_questions}")
    print(f"You have {TIME_LIMIT} seconds to answer each question.")

    # 3. Question Loop
    for i, q in enumerate(questions_for_quiz):
        print(f"\n--- Question {i + 1} of {total_questions} ---")
        print(q["text"])

        # Display choices
        for choice in q["choices"]:
            print(choice)

        # Timer Start
        start_time = time.time()
        
        user_answer = ""
        timed_out = False
        
        # Collect user answer with error handling
        while True:
            try:
                # We use a standard input here, relying on the time check after input is received
                user_answer = input("Your answer (A, B, C, or D): ").strip().upper()
                
                time_taken = time.time() - start_time
                
                # Input validation
                if user_answer not in ["A", "B", "C", "D"]:
                    raise ValueError("Invalid choice. Please enter A, B, C, or D.")
                
                # Check for timeout *after* input is received
                if time_taken > TIME_LIMIT:
                    timed_out = True
                    break

                break # Exit the while loop if input is valid and timely
            except ValueError as e:
                print(f"Error: {e}")

        # 4. Check Answer & Score
        if timed_out:
            print(f"\nTIME'S UP!  (Answer took {time_taken:.2f}s). The correct answer was {q['answer']}. (No points awarded)")
        elif user_answer == q["answer"]:
            print(f"Correct!  (Answered in {time_taken:.2f} seconds)")
            score += 1
        else:
            print(f"Incorrect. The correct answer was {q['answer']}.")

    # 5. End Game Summary and Feedback
    print("\n" + "="*40)
    print("QUIZ FINISHED!")
    print(f"Your final score is: {score} out of {total_questions}")

    # Score Feedback
    if total_questions > 0:
        percentage = (score / total_questions) * 100
        if percentage == 100:
            feedback = "Excellent! You got a perfect score! "
        elif percentage >= 70:
            feedback = "Good! You did a fantastic job! "
        else:
            feedback = "Try Again. Review your answers and keep practicing! "
    else:
        feedback = "No questions were asked."

    print(f"Feedback: {feedback}")
    print("="*40)

# This line ensures the run_quiz function is called when the script is executed
if __name__ == "__main__":
    run_quiz()
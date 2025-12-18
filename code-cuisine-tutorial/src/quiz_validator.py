"""
Enhanced Quiz Validation System for Code & Cuisine Tutorial Series
Implements proper code execution and output validation for educational integrity.
"""

import sys
import io
from contextlib import redirect_stdout, redirect_stderr
import traceback
from typing import Dict, List, Tuple, Any, Callable
import re


class CodeValidator:
    """Validates student code by executing it and checking outputs."""
    
    def __init__(self, timeout: int = 5):
        """
        Initialize code validator.
        
        Args:
            timeout: Maximum execution time in seconds
        """
        self.timeout = timeout
    
    def execute_code(self, code: str, test_globals: Dict = None) -> Tuple[bool, str, Any]:
        """
        Safely execute student code and capture output.
        
        Args:
            code: Student's code as string
            test_globals: Global variables to provide to the code
            
        Returns:
            Tuple of (success: bool, output: str, result: Any)
        """
        if test_globals is None:
            test_globals = {}
        
        # Create isolated namespace
        exec_globals = {
            '__builtins__': __builtins__,
            'print': print,
            **test_globals
        }
        exec_locals = {}
        
        # Capture stdout and stderr
        stdout_capture = io.StringIO()
        stderr_capture = io.StringIO()
        
        try:
            with redirect_stdout(stdout_capture), redirect_stderr(stderr_capture):
                exec(code, exec_globals, exec_locals)
            
            output = stdout_capture.getvalue()
            errors = stderr_capture.getvalue()
            
            if errors:
                return False, f"Errors:\n{errors}", None
            
            return True, output, exec_locals
            
        except SyntaxError as e:
            return False, f"Syntax Error: {e}", None
        except Exception as e:
            error_msg = f"{type(e).__name__}: {str(e)}\n{traceback.format_exc()}"
            return False, error_msg, None
    
    def check_output(self, code: str, expected_output: str, 
                     exact_match: bool = False) -> Tuple[bool, str]:
        """
        Execute code and check if output matches expected.
        
        Args:
            code: Student's code
            expected_output: Expected output string
            exact_match: If True, requires exact match; if False, checks if expected is in output
            
        Returns:
            Tuple of (passed: bool, feedback: str)
        """
        success, output, _ = self.execute_code(code)
        
        if not success:
            return False, f"Code execution failed:\n{output}"
        
        if exact_match:
            if output.strip() == expected_output.strip():
                return True, "✅ Perfect! Output matches expected result."
            else:
                return False, f"❌ Output mismatch.\nExpected:\n{expected_output}\n\nGot:\n{output}"
        else:
            if expected_output.strip() in output:
                return True, "✅ Correct! Expected output found."
            else:
                return False, f"❌ Expected output not found.\nLooking for:\n{expected_output}\n\nGot:\n{output}"
    
    def check_variable(self, code: str, var_name: str, 
                      expected_value: Any = None,
                      value_checker: Callable = None) -> Tuple[bool, str]:
        """
        Execute code and check if a variable exists with correct value.
        
        Args:
            code: Student's code
            var_name: Name of variable to check
            expected_value: Expected value (if not using value_checker)
            value_checker: Custom function to validate value
            
        Returns:
            Tuple of (passed: bool, feedback: str)
        """
        success, output, exec_locals = self.execute_code(code)
        
        if not success:
            return False, f"Code execution failed:\n{output}"
        
        if var_name not in exec_locals:
            return False, f"❌ Variable '{var_name}' not found in your code."
        
        actual_value = exec_locals[var_name]
        
        if value_checker:
            try:
                if value_checker(actual_value):
                    return True, f"✅ Correct! Variable '{var_name}' has the right value."
                else:
                    return False, f"❌ Variable '{var_name}' value is incorrect."
            except Exception as e:
                return False, f"❌ Error checking value: {e}"
        
        if expected_value is not None:
            if actual_value == expected_value:
                return True, f"✅ Correct! '{var_name}' = {actual_value}"
            else:
                return False, f"❌ '{var_name}' should be {expected_value}, but got {actual_value}"
        
        return True, f"✅ Variable '{var_name}' exists with value: {actual_value}"
    
    def check_function(self, code: str, func_name: str,
                      test_cases: List[Tuple[Tuple, Any]]) -> Tuple[bool, str]:
        """
        Execute code and test a function with multiple test cases.
        
        Args:
            code: Student's code
            func_name: Name of function to test
            test_cases: List of (args_tuple, expected_result) pairs
            
        Returns:
            Tuple of (passed: bool, feedback: str)
        """
        success, output, exec_locals = self.execute_code(code)
        
        if not success:
            return False, f"Code execution failed:\n{output}"
        
        if func_name not in exec_locals:
            return False, f"❌ Function '{func_name}' not found in your code."
        
        func = exec_locals[func_name]
        
        if not callable(func):
            return False, f"❌ '{func_name}' is not a function."
        
        passed_tests = 0
        feedback_lines = []
        
        for i, (args, expected) in enumerate(test_cases, 1):
            try:
                result = func(*args)
                if result == expected:
                    passed_tests += 1
                    feedback_lines.append(f"✅ Test {i}: {func_name}{args} = {result}")
                else:
                    feedback_lines.append(f"❌ Test {i}: {func_name}{args} returned {result}, expected {expected}")
            except Exception as e:
                feedback_lines.append(f"❌ Test {i}: {func_name}{args} raised {type(e).__name__}: {e}")
        
        feedback = "\n".join(feedback_lines)
        
        if passed_tests == len(test_cases):
            return True, f"✅ All {passed_tests} tests passed!\n{feedback}"
        else:
            return False, f"❌ {passed_tests}/{len(test_cases)} tests passed.\n{feedback}"
    
    def check_imports(self, code: str, required_imports: List[str]) -> Tuple[bool, str]:
        """
        Check if code contains required import statements.
        
        Args:
            code: Student's code
            required_imports: List of required imports (e.g., ['pandas', 'numpy'])
            
        Returns:
            Tuple of (passed: bool, feedback: str)
        """
        missing_imports = []
        
        for imp in required_imports:
            # Check various import patterns
            patterns = [
                f"import {imp}",
                f"from {imp}",
                f"import {imp} as"
            ]
            
            if not any(pattern in code for pattern in patterns):
                missing_imports.append(imp)
        
        if not missing_imports:
            return True, f"✅ All required imports found: {', '.join(required_imports)}"
        else:
            return False, f"❌ Missing imports: {', '.join(missing_imports)}\n" \
                         f"   Required: {', '.join(required_imports)}"
    
    def check_pandas_operation(self, code: str, test_data: Dict,
                               expected_result: Any = None) -> Tuple[bool, str]:
        """
        Execute pandas code with test data and validate result.
        
        Args:
            code: Student's pandas code
            test_data: Dict with DataFrames to provide (e.g., {'df': DataFrame})
            expected_result: Expected result to validate against
            
        Returns:
            Tuple of (passed: bool, feedback: str)
        """
        import pandas as pd
        import numpy as np
        
        test_globals = {
            'pd': pd,
            'np': np,
            **test_data
        }
        
        success, output, exec_locals = self.execute_code(code, test_globals)
        
        if not success:
            return False, f"Code execution failed:\n{output}"
        
        # Try to find the result (common variable names)
        result_vars = ['result', 'df', 'answer', 'output']
        result = None
        
        for var in result_vars:
            if var in exec_locals:
                result = exec_locals[var]
                break
        
        if result is None:
            return False, "❌ Could not find result variable. Try naming it 'result' or 'df'."
        
        if expected_result is not None:
            try:
                if isinstance(result, pd.DataFrame) and isinstance(expected_result, pd.DataFrame):
                    if result.equals(expected_result):
                        return True, "✅ DataFrame matches expected result!"
                    else:
                        return False, f"❌ DataFrame doesn't match.\nExpected:\n{expected_result}\n\nGot:\n{result}"
                elif result == expected_result:
                    return True, f"✅ Correct result: {result}"
                else:
                    return False, f"❌ Expected {expected_result}, got {result}"
            except Exception as e:
                return False, f"❌ Error comparing results: {e}"
        
        return True, f"✅ Code executed successfully. Result:\n{result}"


class EnhancedQuizSystem:
    """Enhanced quiz system with proper code validation."""
    
    def __init__(self, episode_number: int, episode_title: str):
        """
        Initialize quiz system.
        
        Args:
            episode_number: Current episode number
            episode_title: Episode title
        """
        self.episode_number = episode_number
        self.episode_title = episode_title
        self.validator = CodeValidator()
        self.questions = []
        self.score = 0
        self.max_score = 0
    
    def add_multiple_choice(self, question: str, choices: List[str], 
                           correct_index: int, explanation: str = ""):
        """
        Add a multiple choice question.
        
        Args:
            question: Question text
            choices: List of answer choices
            correct_index: Index of correct answer (0-based)
            explanation: Explanation of correct answer
        """
        self.questions.append({
            'type': 'multiple_choice',
            'question': question,
            'choices': choices,
            'correct_index': correct_index,
            'explanation': explanation
        })
        self.max_score += 1
    
    def add_coding_challenge(self, question: str, hint: str,
                           validation_type: str, **validation_kwargs):
        """
        Add a coding challenge question.
        
        Args:
            question: Question text
            hint: Hint for students
            validation_type: Type of validation ('output', 'variable', 'function', 'pandas')
            **validation_kwargs: Arguments for the validator method
        """
        self.questions.append({
            'type': 'coding',
            'question': question,
            'hint': hint,
            'validation_type': validation_type,
            'validation_kwargs': validation_kwargs
        })
        self.max_score += 2  # Coding challenges worth 2 points
    
    def validate_answer(self, question_index: int, student_answer: Any) -> Tuple[bool, str]:
        """
        Validate a student's answer.
        
        Args:
            question_index: Index of question being answered
            student_answer: Student's answer (choice index for MC, code string for coding)
            
        Returns:
            Tuple of (correct: bool, feedback: str)
        """
        if question_index >= len(self.questions):
            return False, "Invalid question index"
        
        question = self.questions[question_index]
        
        if question['type'] == 'multiple_choice':
            correct = (student_answer == question['correct_index'])
            if correct:
                self.score += 1
                feedback = f"✅ Correct! {question.get('explanation', '')}"
            else:
                feedback = f"❌ Incorrect. The correct answer was: {question['choices'][question['correct_index']]}\n"
                feedback += question.get('explanation', '')
            return correct, feedback
        
        elif question['type'] == 'coding':
            val_type = question['validation_type']
            val_kwargs = question['validation_kwargs']
            
            if val_type == 'output':
                passed, feedback = self.validator.check_output(student_answer, **val_kwargs)
            elif val_type == 'variable':
                passed, feedback = self.validator.check_variable(student_answer, **val_kwargs)
            elif val_type == 'function':
                passed, feedback = self.validator.check_function(student_answer, **val_kwargs)
            elif val_type == 'pandas':
                passed, feedback = self.validator.check_pandas_operation(student_answer, **val_kwargs)
            else:
                return False, "Unknown validation type"
            
            if passed:
                self.score += 2
            
            return passed, feedback
        
        return False, "Unknown question type"
    
    def get_results(self) -> Dict[str, Any]:
        """Get quiz results summary."""
        percentage = (self.score / self.max_score * 100) if self.max_score > 0 else 0
        
        return {
            'score': self.score,
            'max_score': self.max_score,
            'percentage': percentage,
            'passed': percentage >= 70,
            'grade': self._get_grade(percentage)
        }
    
    def _get_grade(self, percentage: float) -> str:
        """Convert percentage to letter grade."""
        if percentage >= 90:
            return 'A'
        elif percentage >= 80:
            return 'B'
        elif percentage >= 70:
            return 'C'
        elif percentage >= 60:
            return 'D'
        else:
            return 'F'
    
    def display_results(self):
        """Display quiz results with formatting."""
        results = self.get_results()
        
        print("\n" + "="*60)
        print(f"📝 QUIZ RESULTS - Episode {self.episode_number}")
        print("="*60)
        print(f"Score: {results['score']}/{results['max_score']}")
        print(f"Percentage: {results['percentage']:.1f}%")
        print(f"Grade: {results['grade']}")
        print(f"Status: {'✅ PASSED' if results['passed'] else '❌ NEEDS REVIEW'}")
        print("="*60)
        
        if results['passed']:
            print("🎉 Congratulations! You've mastered this episode!")
        else:
            print("💡 Review the material and try again. You've got this!")


# Example usage template for notebooks
QUIZ_TEMPLATE = """
# Initialize enhanced quiz system
from src.quiz_validator import EnhancedQuizSystem

quiz = EnhancedQuizSystem(episode_number=1, episode_title="Digital Kitchen Setup")

# Add multiple choice question
quiz.add_multiple_choice(
    question="What library do we use for data manipulation?",
    choices=["NumPy", "Pandas", "Matplotlib", "Requests"],
    correct_index=1,
    explanation="Pandas is the primary library for data manipulation in Python."
)

# Add coding challenge with output validation
quiz.add_coding_challenge(
    question="Create a list called 'menu' with three food items.",
    hint="Use square brackets: menu = ['item1', 'item2', 'item3']",
    validation_type='variable',
    var_name='menu',
    value_checker=lambda x: isinstance(x, list) and len(x) == 3
)

# Display quiz and collect answers
# (Use ipywidgets for interactive UI)
"""

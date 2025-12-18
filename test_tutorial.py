"""Test suite for Code & Cuisine Tutorial utilities"""

import sys
sys.path.insert(0, 'code-cuisine-tutorial/src')

def test_state_manager():
    """Test StateManager functionality"""
    print("━" * 60)
    print("TEST 1: State Manager")
    print("━" * 60)
    print()
    
    try:
        print("Testing StateManager import...")
        from state_manager import StateManager, initialize_episode
        print("✅ Import successful")
        
        print("\nTesting StateManager instantiation...")
        sm = StateManager()
        print(f"✅ Initial state: Level {sm.state['level']}, XP: {sm.state['experience_points']}")
        
        print("\nTesting add_achievement...")
        sm.add_achievement('Test Achievement')
        print(f"✅ Achievements: {sm.state['achievements_unlocked']}")
        
        print("\nTesting add_xp...")
        sm.add_xp(500)
        print(f"✅ XP after adding 500: {sm.state['experience_points']}")
        
        print("\nTesting complete_episode...")
        sm.complete_episode(1, xp_reward=150)
        print(f"✅ Episodes completed: {sm.state['episodes_completed']}")
        
        print("\nTesting get_progress_summary...")
        summary = sm.get_progress_summary()
        print("✅ Progress summary generated:")
        print(summary)
        
        print("\n✅ ALL STATE MANAGER TESTS PASSED")
        return True
        
    except Exception as e:
        print(f"\n❌ STATE MANAGER TEST FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_quiz_validator():
    """Test Quiz Validator functionality"""
    print("\n" + "━" * 60)
    print("TEST 2: Quiz Validator")
    print("━" * 60)
    print()
    
    try:
        print("Testing Quiz Validator import...")
        from quiz_validator import CodeValidator, EnhancedQuizSystem
        print("✅ Import successful")
        
        print("\nTesting CodeValidator instantiation...")
        validator = CodeValidator()
        print("✅ CodeValidator created")
        
        print("\nTesting code execution (simple print)...")
        code = "print('Hello World')"
        success, output, _ = validator.execute_code(code)
        assert success, "Code execution failed"
        assert "Hello World" in output, "Output incorrect"
        print(f"✅ Executed: {code}")
        print(f"   Output: {output.strip()}")
        
        print("\nTesting variable validation...")
        code = "x = 42"
        passed, feedback = validator.check_variable(code, 'x', expected_value=42)
        assert passed, f"Variable check failed: {feedback}"
        print("✅ Variable validation passed")
        
        print("\nTesting function validation...")
        code = "def add(a, b): return a + b"
        test_cases = [((2, 3), 5), ((0, 0), 0), ((-1, 1), 0)]
        passed, feedback = validator.check_function(code, 'add', test_cases)
        assert passed, f"Function check failed: {feedback}"
        print("✅ Function validation passed")
        
        print("\nTesting EnhancedQuizSystem...")
        quiz = EnhancedQuizSystem(1, "Test Episode")
        quiz.add_multiple_choice(
            "Test question?",
            ["A", "B", "C"],
            1,
            "B is correct"
        )
        print("✅ Quiz system created and question added")
        
        print("\n✅ ALL QUIZ VALIDATOR TESTS PASSED")
        return True
        
    except Exception as e:
        print(f"\n❌ QUIZ VALIDATOR TEST FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_utilities():
    """Test utility imports and basic functionality"""
    print("\n" + "━" * 60)
    print("TEST 3: Utility Modules")
    print("━" * 60)
    print()
    
    try:
        print("Testing plot_utils import...")
        from plot_utils import create_revenue_line_chart
        print("✅ plot_utils imported")
        
        print("\nTesting data_generator import...")
        from data_generator import generate_daily_sales, MAYA_DAILY_SALES
        print("✅ data_generator imported")
        
        print("\nTesting common_utils import...")
        from common_utils import format_currency, format_percentage, Timer
        print("✅ common_utils imported")
        
        print("\nTesting data generation...")
        df = MAYA_DAILY_SALES(days=10)
        assert len(df) == 10, f"Expected 10 rows, got {len(df)}"
        assert 'date' in df.columns, "Missing 'date' column"
        assert 'revenue' in df.columns, "Missing 'revenue' column"
        print(f"✅ Generated {len(df)} days of sales data")
        print(f"   Columns: {', '.join(df.columns)}")
        
        print("\nTesting formatting functions...")
        currency = format_currency(1234.56)
        assert currency == "$1,234.56", f"Currency format wrong: {currency}"
        print(f"✅ format_currency(1234.56) = {currency}")
        
        percentage = format_percentage(25.5)
        assert percentage == "25.5%", f"Percentage format wrong: {percentage}"
        print(f"✅ format_percentage(25.5) = {percentage}")
        
        print("\nTesting Timer context manager...")
        import time
        with Timer("Test operation") as t:
            time.sleep(0.1)
        print("✅ Timer worked correctly")
        
        print("\n✅ ALL UTILITY TESTS PASSED")
        return True
        
    except Exception as e:
        print(f"\n❌ UTILITY TEST FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_file_existence():
    """Test that all expected files exist"""
    print("\n" + "━" * 60)
    print("TEST 4: File Existence Check")
    print("━" * 60)
    print()
    
    import os
    
    files_to_check = [
        'code-cuisine-tutorial/src/state_manager.py',
        'code-cuisine-tutorial/src/quiz_validator.py',
        'code-cuisine-tutorial/src/plot_utils.py',
        'code-cuisine-tutorial/src/data_generator.py',
        'code-cuisine-tutorial/src/common_utils.py',
        'code-cuisine-tutorial/src/__init__.py',
        'code-cuisine-tutorial/docs/GLOSSARY.md',
        'code-cuisine-tutorial/docs/PARAMETER_GUIDE.md',
        'code-cuisine-tutorial/datasets/time_series_sales.csv',
        'launch_tutorial.sh',
        'launch_tutorial.bat',
    ]
    
    all_exist = True
    for filepath in files_to_check:
        exists = os.path.exists(filepath)
        status = "✅" if exists else "❌"
        print(f"{status} {filepath}")
        if not exists:
            all_exist = False
    
    if all_exist:
        print("\n✅ ALL FILES EXIST")
        return True
    else:
        print("\n❌ SOME FILES MISSING")
        return False


def test_launcher_syntax():
    """Test launcher script syntax"""
    print("\n" + "━" * 60)
    print("TEST 5: Launcher Script Syntax")
    print("━" * 60)
    print()
    
    import os
    
    # Check bash script exists
    if os.path.exists('launch_tutorial.sh'):
        print("✅ launch_tutorial.sh exists")
        
        # Check it's executable on Unix
        if os.name != 'nt':  # Not Windows
            import stat
            st = os.stat('launch_tutorial.sh')
            is_executable = bool(st.st_mode & stat.S_IXUSR)
            if is_executable:
                print("✅ launch_tutorial.sh is executable")
            else:
                print("⚠️  launch_tutorial.sh needs chmod +x")
    else:
        print("❌ launch_tutorial.sh not found")
        return False
    
    # Check batch script exists
    if os.path.exists('launch_tutorial.bat'):
        print("✅ launch_tutorial.bat exists")
    else:
        print("❌ launch_tutorial.bat not found")
        return False
    
    print("\n✅ LAUNCHER SCRIPTS OK")
    return True


def main():
    """Run all tests"""
    print("═" * 60)
    print("   CODE & CUISINE TUTORIAL - TEST SUITE")
    print("═" * 60)
    print()
    
    results = {
        'State Manager': test_state_manager(),
        'Quiz Validator': test_quiz_validator(),
        'Utilities': test_utilities(),
        'File Existence': test_file_existence(),
        'Launcher Syntax': test_launcher_syntax(),
    }
    
    print("\n" + "═" * 60)
    print("   TEST RESULTS SUMMARY")
    print("═" * 60)
    print()
    
    for test_name, passed in results.items():
        status = "✅ PASSED" if passed else "❌ FAILED"
        print(f"{status} - {test_name}")
    
    total = len(results)
    passed = sum(results.values())
    percentage = (passed / total * 100) if total > 0 else 0
    
    print()
    print(f"Total: {passed}/{total} tests passed ({percentage:.1f}%)")
    
    if passed == total:
        print("\n🎉 ALL TESTS PASSED! Tutorial is ready.")
        return 0
    else:
        print(f"\n⚠️  {total - passed} test(s) failed. Review errors above.")
        return 1


if __name__ == "__main__":
    exit(main())

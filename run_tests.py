
import pytest
import time

def main():
    """Runs the pytest test suite for a specified number of iterations."""
    iterations = 30
    for i in range(iterations):
        print(f"--- Running Test Iteration {i + 1}/{iterations} ---")
        start_time = time.time()
        
        # Run pytest programmatically
        # -s: to show print statements (if any)
        # -v: for verbose output
        exit_code = pytest.main(['-v', 'code-cuisine-tutorial/tests/'])
        
        end_time = time.time()
        duration = end_time - start_time
        
        print(f"--- Iteration {i + 1} finished in {duration:.2f} seconds ---")
        
        if exit_code != 0:
            print(f"!!! Tests failed on iteration {i + 1}. Aborting. !!!")
            break
        
        # Optional: Add a small delay between iterations if needed
        # time.sleep(1)

if __name__ == "__main__":
    main()

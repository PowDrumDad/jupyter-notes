
import subprocess
import sys
import time

def main():
    """Runs the notebook test script for a specified number of iterations."""
    iterations = 30
    notebook_test_script = "test_notebooks.py"
    
    python_executable = sys.executable # Path to the current Python interpreter (from .venv)

    for i in range(iterations):
        print(f"--- Running Notebook Test Iteration {i + 1}/{iterations} ---")
        start_time = time.time()
        
        try:
            result = subprocess.run(
                [python_executable, notebook_test_script],
                capture_output=True,
                text=True,
                check=True,
                encoding='utf-8'
            )
            print(result.stdout)
            if result.stderr:
                print("--- STDERR ---")
                print(result.stderr)
            
        except subprocess.CalledProcessError as e:
            print(f"!!! Notebook tests FAILED on iteration {i + 1}. Aborting. !!!")
            print("--- STDOUT ---")
            print(e.stdout)
            print("--- STDERR ---")
            print(e.stderr)
            sys.exit(1)
            
        end_time = time.time()
        duration = end_time - start_time
        print(f"--- Iteration {i + 1} finished in {duration:.2f} seconds ---")
        
        # Optional: Add a small delay between iterations if needed
        # time.sleep(1)

    print("\nAll notebook test iterations completed successfully!")
    sys.exit(0)

if __name__ == "__main__":
    main()

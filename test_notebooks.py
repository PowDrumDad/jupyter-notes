import os
import subprocess
import sys
from pathlib import Path

def test_notebooks():
    """
    Executes all Jupyter notebooks in the 'episodes' directory and reports any failures.
    """
    project_root = Path(__file__).parent.resolve()
    notebook_dir = project_root / 'code-cuisine-tutorial' / 'episodes'
    notebook_files = sorted(notebook_dir.glob('*.ipynb'))
    
    # Create a temporary directory for the output notebooks
    output_dir = project_root / 'temp_notebook_outputs'
    output_dir.mkdir(exist_ok=True)
    
    failures = []
    successes = []
    
    for notebook in notebook_files:
        print(f"--- Testing notebook: {notebook.name} ---")
        
        # The path to the jupyter executable in the virtual environment
        jupyter_executable = os.path.join(os.path.dirname(sys.executable), 'jupyter')

        command = [
            jupyter_executable,
            'nbconvert',
            '--to', 'notebook',
            '--execute',
            str(notebook.name), # Pass only the filename
            '--output-dir', str(output_dir)
        ]
        
        try:
            # We need to run this from the notebook's directory for paths to work correctly
            result = subprocess.run(
                command, 
                capture_output=True, 
                text=True, 
                check=True, 
                cwd=notebook.parent,
                encoding='utf-8'
            )
            print(f"--- {notebook.name} PASSED ---")
            successes.append(notebook.name)
        except subprocess.CalledProcessError as e:
            print(f"!!! {notebook.name} FAILED !!!")
            print("--- STDOUT ---")
            print(e.stdout)
            print("--- STDERR ---")
            print(e.stderr)
            failures.append(notebook.name)

    # Clean up the temporary output directory
    for f in output_dir.glob('*'):
        f.unlink()
    output_dir.rmdir()
            
    print("\n--- Test Summary ---")
    print(f"Successful notebooks: {len(successes)}/{len(notebook_files)}")
    for s in successes:
        print(f"  - {s}")
        
    if failures:
        print(f"\nFailed notebooks: {len(failures)}/{len(notebook_files)}")
        for f in failures:
            print(f"  - {f}")
        sys.exit(1)
    else:
        print("\nAll notebooks executed successfully!")
        sys.exit(0)

if __name__ == "__main__":
    test_notebooks()
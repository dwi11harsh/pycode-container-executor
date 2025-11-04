import sys
import json
import subprocess
import os
from tempfile import NamedTemporaryFile

def execute_python_code(code_string):
    """
    Safely execute Python code and return the output
    """
    try:
        # temp file for code
        with NamedTemporaryFile(mode='w', suffix='.py', delete=False) as temp_file:
            temp_file.write(code_string)
            temp_file_path = temp_file.name
        
        # code execution
        result = subprocess.run(
            [sys.executable, temp_file_path],
            capture_output=True,
            text=True,
            timeout=30,  # timeout
            cwd='/home/runner'  # run in user's home directory
        )
        
        # clean up the temp file
        os.unlink(temp_file_path)
        
        # return results
        output = {
            'success': result.returncode == 0,
            'stdout': result.stdout,
            'stderr': result.stderr,
            'return_code': result.returncode
        }
        
        return output
        
    except subprocess.TimeoutExpired:
        return {
            'success': False,
            'stdout': '',
            'stderr': 'Error: Code execution timed out (30 seconds)',
            'return_code': -1
        }
    except Exception as e:
        return {
            'success': False,
            'stdout': '',
            'stderr': f'System error: {str(e)}',
            'return_code': -1
        }

def main():
    """
    Main function that runs in the container
    """
    # get i/p from env
    python_code = os.environ.get('PYTHON_CODE', '')
    
    if not python_code:
        print(json.dumps({
            'success': False,
            'stdout': '',
            'stderr': 'No Python code provided',
            'return_code': -1
        }))
        return
    
    # fingers crossed
    result = execute_python_code(python_code)
    
    # heck yeah!
    print(json.dumps(result))

if __name__ == '__main__':
    main()
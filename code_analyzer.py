# src/code_analyzer.py
import subprocess
import os

class CodeAnalyzer:
    def __init__(self, repo_path):
        self.repo_path = repo_path

    def run_flake8(self, file_path=None):
        """
        Run flake8 on a specific file or entire repo.
        Returns a list of issues found.
        """
        target = file_path if file_path else self.repo_path
        result = subprocess.run(
            ['flake8', target],
            capture_output=True,
            text=True
        )
        return result.stdout.splitlines()

    def analyze_files(self, files):
        """
        Analyze a list of files and return a dictionary with file:issues
        """
        report = {}
        for file in files:
            # Make full path relative to repo folder
            file_path = os.path.join(self.repo_path, file)
            if os.path.exists(file_path):
                report[file] = self.run_flake8(file_path)
            else:
                report[file] = ["File not found."]
        return report

def get_all_python_files(repo_path):
    """
    Recursively get all .py files in the repo folder
    """
    py_files = []
    for root, dirs, files in os.walk(repo_path):
        for file in files:
            if file.endswith(".py"):
                # Store relative path to repo folder
                relative_path = os.path.relpath(os.path.join(root, file), repo_path)
                py_files.append(relative_path)
    return py_files

# -------------------- MAIN --------------------
if __name__ == "__main__":
    # Local folder where your GitHub repo is cloned
    repo_path = "repo"  # GitClient will clone https://github.com/SnehaGhosh11/pr-review-agent here
    
    # Check if repo folder exists
    if not os.path.exists(repo_path):
        print(f"Repo folder '{repo_path}' not found. Please clone your repo first using GitClient.")
    else:
        analyzer = CodeAnalyzer(repo_path)
        
        # Get all Python files in the repo
        python_files = get_all_python_files(repo_path)
        
        if not python_files:
            print("No Python files found in repo.")
        else:
            report = analyzer.analyze_files(python_files)
            for file, issues in report.items():
                print(f"\nFile: {file}")
                if issues:
                    for issue in issues:
                        print(issue)
                else:
                    print("No issues found.")

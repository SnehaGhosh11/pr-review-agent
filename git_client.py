# src/git_client.py
from git import Repo
import os

class GitClient:
    def __init__(self, repo_url, local_path='repo'):
        self.repo_url = repo_url
        self.local_path = local_path

    def clone_repo(self):
        """Clone the repository if it doesn't exist locally"""
        if not os.path.exists(self.local_path):
            print(f"Cloning repo from {self.repo_url}...")
            Repo.clone_from(self.repo_url, self.local_path)
            print("Clone complete.")
        else:
            print("Repo already exists locally.")

    def checkout_branch(self, branch_name='main'):
        """Checkout a specific branch"""
        repo = Repo(self.local_path)
        repo.git.checkout(branch_name)
        print(f"Checked out branch {branch_name}")

    def get_changed_files(self):
        """Return a list of files with uncommitted changes"""
        repo = Repo(self.local_path)
        changed_files = [item.a_path for item in repo.index.diff(None)]
        return changed_files

    def get_diff_files(self, base_branch='main', feature_branch=None):
        """
        Return a list of files changed between base_branch and feature_branch.
        If feature_branch is None, uses the current checked-out branch.
        """
        repo = Repo(self.local_path)
        if not feature_branch:
            feature_branch = repo.active_branch.name

        # Fetch latest changes from remote
        repo.remotes.origin.fetch()

        # Get diff between base_branch and feature_branch
        diff_files = repo.git.diff(f'origin/{base_branch}..{feature_branch}', name_only=True)
        return diff_files.splitlines()

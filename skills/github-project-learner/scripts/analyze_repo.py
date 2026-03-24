import argparse
import os
import shutil
import tempfile
import subprocess
import json
from pathlib import Path

def clone_repo(url, target_dir):
    """Clones a git repository to a target directory."""
    try:
        subprocess.check_call(["git", "clone", "--depth", "1", url, target_dir], stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
        return True
    except subprocess.CalledProcessError:
        return False

def get_file_tree(root_dir, max_depth=2):
    """Generates a simplified file tree structure."""
    tree_lines = []
    root = Path(root_dir)
    
    # Walk the directory
    for path in sorted(root.rglob("*")):
        try:
            rel_path = path.relative_to(root)
            depth = len(rel_path.parts)
            
            # Skip hidden files/dirs (starting with .)
            if any(part.startswith(".") for part in rel_path.parts):
                continue
                
            if depth > max_depth:
                continue
                
            indent = "  " * (depth - 1)
            if path.is_dir():
                tree_lines.append(f"{indent}📂 {rel_path.name}/")
            else:
                tree_lines.append(f"{indent}📄 {rel_path.name}")
        except ValueError:
            continue
            
    return "\n".join(tree_lines[:100]) # Limit to 100 lines to avoid massive output

def read_key_file(file_path, max_lines=50):
    """Reads content of a file with line limit."""
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            lines = f.readlines()
            content = "".join(lines[:max_lines])
            if len(lines) > max_lines:
                content += f"\n... (truncated, total lines: {len(lines)})"
            return content
    except Exception as e:
        return f"Error reading file: {str(e)}"

def analyze(repo_url, output_file):
    print(f"Analyzing {repo_url}...")
    
    with tempfile.TemporaryDirectory() as temp_dir:
        repo_name = repo_url.split("/")[-1].replace(".git", "")
        repo_path = os.path.join(temp_dir, repo_name)
        
        if not clone_repo(repo_url, repo_path):
            print(f"Failed to clone {repo_url}")
            return
            
        print(f"Cloned to temporary directory. Scanning structure...")
        
        analysis = {
            "url": repo_url,
            "structure": get_file_tree(repo_path),
            "key_files": {}
        }
        
        # List of interesting files to look for
        key_filenames = [
            "README.md", "package.json", "requirements.txt", "pom.xml", 
            "build.gradle", "go.mod", "Cargo.toml", "Gemfile", "composer.json",
            "CONTRIBUTING.md", "Dockerfile", "docker-compose.yml"
        ]
        
        for fname in key_filenames:
            fpath = os.path.join(repo_path, fname)
            if os.path.exists(fpath):
                analysis["key_files"][fname] = read_key_file(fpath)
                
        # Save results
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(analysis, f, indent=2, ensure_ascii=False)
            
        print(f"Analysis complete! Results saved to {output_file}")
        print("\nRepository Structure Preview:")
        print(analysis["structure"])
        print("\nKey Files Found:", ", ".join(analysis["key_files"].keys()))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Analyze a GitHub repository")
    parser.add_argument("--url", required=True, help="GitHub repository URL")
    parser.add_argument("--output", default="repo_analysis.json", help="Output JSON file")
    args = parser.parse_args()
    
    analyze(args.url, args.output)

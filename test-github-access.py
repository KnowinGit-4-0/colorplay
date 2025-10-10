from github import Github

# Your personal access token
TOKEN = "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"

# Test repository access
g = Github(TOKEN)

print("Testing GitHub access...")
print("-" * 40)

try:
    # Get current user
    user = g.get_user()
    print(f"✅ Authenticated as: {user.login}")
    
    # List user's repositories
    print(f"✅ Found {user.public_repos} public repos")
    
    # Try to find colorplay repo
    repos = list(user.get_repos())
    repo_names = [repo.name for repo in repos]
    
    print("📁 Your repositories:")
    for repo_name in repo_names[:10]:  # Show first 10
        print(f"   - {repo_name}")
    
    if "colorplay" in repo_names:
        print("✅ Found 'colorplay' repository!")
        colorplay_repo = user.get_repo("colorplay")
        print(f"   Repository URL: {colorplay_repo.html_url}")
    else:
        print("❌ 'colorplay' repository not found in your account")
        print("💡 You may need to:")
        print("   1. Create the repository on GitHub first")
        print("   2. Push your local code to GitHub")
        print("   3. Make sure the token has 'repo' permissions")
        
except Exception as e:
    print(f"❌ Error: {e}")
    print("💡 Check your token permissions and try again")
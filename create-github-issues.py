from github import Github

# Your personal access token
TOKEN = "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"

# Repository details
ORG_NAME = "KnowinGit-4-0"
REPO_NAME = "colorplay"

# Issue types for variety
issue_types = [
    "Change background color to a different shade",
    "Update hover effect color",
    "Modify button border radius",
    "Adjust button padding size",
    "Change text font weight",
    "Add border styling",
    "Update shadow effect",
    "Add transform hover effect",
    "Change transition duration",
    "Add ring effect on hover"
]

# Generate 60 issues
issues = []
for i in range(1, 61):
    button_num = str(i).zfill(2)
    issue_type = issue_types[(i - 1) % len(issue_types)]
    
    issue = {
        "title": f"Button {i}",
        "body": f"**Task:** {issue_type}\n\n**File:** `src/components/buttons/Button{button_num}.js`"
    }
    issues.append(issue)

# Create issues on GitHub
g = Github(TOKEN)

# Try to get repo (handle both user and org repos)
try:
    repo = g.get_repo(f"{ORG_NAME}/{REPO_NAME}")
except:
    # If org doesn't work, try as a user repo
    repo = g.get_user().get_repo(REPO_NAME)

print("Creating 60 issues for ColorPlay project...")
print("-" * 50)

for i, issue in enumerate(issues, 1):
    try:
        created_issue = repo.create_issue(
            title=issue["title"], 
            body=issue["body"],
            labels=["good first issue", "enhancement"]
        )
        print(f"✅ Created: {issue['title']} (#{created_issue.number})")
    except Exception as e:
        print(f"❌ Failed to create {issue['title']}: {str(e)}")

print("-" * 50)
print("🎉 All issues created successfully!")
print(f"Check them out at: https://github.com/{ORG_NAME}/{REPO_NAME}/issues")
from jira import JIRA

Jira_token = "your_jira_api_token_here"  # 👈 replace with your actual Jira API token

jira = JIRA(
    server="https://sr20551481.atlassian.net",
    basic_auth=("sr20551481@gmail.com", Jira_token)
)

print("Connected to Jira!")

# Print available projects
projects = jira.projects()
for project in projects:
    print(project.key, project.name)
    #commment

# crete an issue
issue_dict = {
    "project": {"key": "DEV"},   # 👈 replace with actual key
    "summary": "Test issue from Python",
    "description": "Created via API",
    "issuetype": {"name": "Task"}
}

new_issue = jira.create_issue(fields=issue_dict)
print(f"Issue created: {new_issue.key}")
# Get issue details
issue_key = new_issue.key   # 👈 replace with actual issue key
issue = jira.issue(issue_key)
print(f"Issue {issue.key}: {issue.fields.summary} - {issue.fields.description}")

#!/usr/bin/env python3
"""
GitHub Activity Analyzer
Implements the github-activity-analyzer skill methodology for any user
"""

import os
import requests
import json
import re
import sys
from datetime import datetime, timedelta
import urllib3

# Disable SSL warnings for corporate environments
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def parse_user_request(user_input=None, username=None, days=None):
    """Extract username and time period from user request or command line arguments."""
    
    # If direct parameters provided, use them
    if username and days:
        return {
            'username': username,
            'days': days,
            'since_date': (datetime.now() - timedelta(days=days)).isoformat()
        }
    
    # If command line arguments provided
    if len(sys.argv) >= 3:
        return {
            'username': sys.argv[1],
            'days': int(sys.argv[2]),
            'since_date': (datetime.now() - timedelta(days=int(sys.argv[2]))).isoformat()
        }
    
    # Parse from user input string if provided
    if user_input:
        # Extract username (GitHub username format validation)
        username_pattern = r'\b([a-zA-Z0-9][a-zA-Z0-9_-]{0,38})\b'
        username_matches = re.findall(username_pattern, user_input)
        
        # Extract time period (days, weeks, months)
        time_patterns = [
            r'(\d+)\s*days?',
            r'(\d+)\s*weeks?',  # Convert to days
            r'(\d+)\s*months?', # Convert to days
            r'past\s+(\d+)\s*days?',
            r'last\s+(\d+)\s*weeks?',
        ]
        
        days = 14  # Default
        for pattern in time_patterns:
            match = re.search(pattern, user_input.lower())
            if match:
                num = int(match.group(1))
                if 'week' in pattern:
                    days = num * 7
                elif 'month' in pattern:
                    days = num * 30
                else:
                    days = num
                break
        
        if username_matches:
            return {
                'username': username_matches[0],
                'days': days,
                'since_date': (datetime.now() - timedelta(days=days)).isoformat()
            }
    
    # Default fallback (should not be used in skill context)
    raise ValueError("No username provided. Please specify GitHub username and optional time period.")

def get_github_activity(username, days=14):
    """
    Collect comprehensive GitHub activity using efficient Search API.
    """
    github_token = os.environ.get('GITHUB_TOKEN')
    if not github_token:
        print('ERROR: GitHub token required. GITHUB_TOKEN environment variable not found.')
        return None
    
    headers = {
        'Authorization': f'Bearer {github_token}',
        'Accept': 'application/vnd.github.v3+json',
        'User-Agent': 'Manulife-GitHub-Activity-Analyzer'
    }
    
    since_date = (datetime.now() - timedelta(days=days)).isoformat()
    
    print(f'Analyzing GitHub activity for {username} over past {days} days...')
    print(f'Period: {since_date[:10]} to {datetime.now().strftime("%Y-%m-%d")}')
    print('=' * 60)
    
    activity_data = {
        'username': username,
        'period_days': days,
        'since_date': since_date,
        'pull_requests': [],
        'commits': [],
        'issues': [],
        'reviews': [],
        'repositories': set(),
        'organizations': ['manulife-ca', 'manulife-innersource']
    }
    
    # 1. Search for pull requests authored by user
    print("🔍 Searching for pull requests...")
    search_url = 'https://api.github.com/search/issues'
    prs_query = f'author:{username} type:pr created:>={since_date[:10]}'
    
    try:
        pr_response = requests.get(search_url, headers=headers, params={'q': prs_query, 'per_page': 100}, verify=False, timeout=30)
        
        if pr_response.status_code == 200:
            pr_data = pr_response.json()
            print(f"  Found {pr_data.get('total_count', 0)} pull requests")
            
            for pr in pr_data.get('items', []):
                repo_name = pr['repository_url'].split('/')[-2] + '/' + pr['repository_url'].split('/')[-1]
                activity_data['repositories'].add(repo_name)
                
                # Get detailed PR information
                pr_url = pr['pull_request']['url']
                pr_details = requests.get(pr_url, headers=headers, verify=False, timeout=30)
                if pr_details.status_code == 200:
                    pr_info = pr_details.json()
                    activity_data['pull_requests'].append({
                        'repository': repo_name,
                        'number': pr['number'],
                        'title': pr['title'],
                        'state': pr['state'],
                        'created_at': pr['created_at'],
                        'updated_at': pr['updated_at'],
                        'merged_at': pr_info.get('merged_at'),
                        'additions': pr_info.get('additions', 0),
                        'deletions': pr_info.get('deletions', 0),
                        'changed_files': pr_info.get('changed_files', 0),
                        'review_comments': pr_info.get('review_comments', 0),
                        'html_url': pr['html_url']
                    })
        else:
            print(f"  Error searching PRs: {pr_response.status_code} - {pr_response.text[:200]}")
    except Exception as e:
        print(f"  Error searching PRs: {e}")
    
    # 2. Search for issues created by user
    print("🔍 Searching for issues...")
    issues_query = f'author:{username} type:issue created:>={since_date[:10]}'
    
    try:
        issues_response = requests.get(search_url, headers=headers, params={'q': issues_query, 'per_page': 100}, verify=False, timeout=30)
        
        if issues_response.status_code == 200:
            issues_data = issues_response.json()
            print(f"  Found {issues_data.get('total_count', 0)} issues")
            
            for issue in issues_data.get('items', []):
                repo_name = issue['repository_url'].split('/')[-2] + '/' + issue['repository_url'].split('/')[-1]
                activity_data['repositories'].add(repo_name)
                
                activity_data['issues'].append({
                    'repository': repo_name,
                    'number': issue['number'],
                    'title': issue['title'],
                    'state': issue['state'],
                    'created_at': issue['created_at'],
                    'html_url': issue['html_url']
                })
        else:
            print(f"  Error searching issues: {issues_response.status_code}")
    except Exception as e:
        print(f"  Error searching issues: {e}")
    
    # 3. Get user's recent commits from events API  
    print("🔍 Searching for commits...")
    try:
        events_response = requests.get(f'https://api.github.com/users/{username}/events', 
                                     headers=headers, params={'per_page': 100}, verify=False, timeout=30)
        
        if events_response.status_code == 200:
            events = events_response.json()
            commit_count = 0
            
            for event in events:
                if (event['type'] == 'PushEvent' and 
                    event['created_at'] >= since_date):
                    repo_name = event['repo']['name']
                    activity_data['repositories'].add(repo_name)
                    
                    for commit in event.get('payload', {}).get('commits', []):
                        commit_count += 1
                        activity_data['commits'].append({
                            'repository': repo_name,
                            'sha': commit['sha'][:8],
                            'message': commit['message'],
                            'date': event['created_at'],
                            'html_url': f"https://github.com/{repo_name}/commit/{commit['sha']}"
                        })
            
            print(f"  Found {commit_count} commits")
        else:
            print(f"  Error fetching events: {events_response.status_code}")
    except Exception as e:
        print(f"  Error fetching commits: {e}")
    
    # 4. Search for reviews (much more efficient than repo iteration)
    print("🔍 Searching for code reviews...")
    reviews_query = f'reviewed-by:{username} type:pr updated:>={since_date[:10]}'
    
    try:
        reviews_response = requests.get(search_url, headers=headers, params={'q': reviews_query, 'per_page': 100}, verify=False, timeout=30)
        
        if reviews_response.status_code == 200:
            reviews_data = reviews_response.json()
            print(f"  Found {reviews_data.get('total_count', 0)} PRs with reviews")
            
            for pr in reviews_data.get('items', []):
                repo_name = pr['repository_url'].split('/')[-2] + '/' + pr['repository_url'].split('/')[-1]
                activity_data['repositories'].add(repo_name)
                
                # Get review details
                reviews_url = pr['pull_request']['url'].replace('/pulls/', '/pulls/').replace('/pull/', '/pulls/') + '/reviews'
                pr_reviews = requests.get(reviews_url, headers=headers, verify=False, timeout=30)
                
                if pr_reviews.status_code == 200:
                    for review in pr_reviews.json():
                        if (review['user'] and 
                            review['user']['login'] == username and 
                            review['submitted_at'] and
                            review['submitted_at'] >= since_date):
                            
                            activity_data['reviews'].append({
                                'repository': repo_name,
                                'pr_number': pr['number'],
                                'pr_title': pr['title'],
                                'state': review['state'],
                                'submitted_at': review['submitted_at'],
                                'body': review['body'] or '',
                                'html_url': review['html_url']
                            })
        else:
            print(f"  Error searching reviews: {reviews_response.status_code}")
    except Exception as e:
        print(f"  Error searching reviews: {e}")
    
    # Convert set to list for JSON serialization
    activity_data['repositories'] = list(activity_data['repositories'])
    
    return activity_data

def analyze_activity(activity_data):
    """Generate comprehensive analysis and metrics from GitHub activity data."""
    username = activity_data['username']
    days = activity_data['period_days']
    
    # Basic metrics
    total_prs = len(activity_data['pull_requests'])
    total_commits = len(activity_data['commits'])
    total_reviews = len(activity_data['reviews'])
    total_issues = len(activity_data['issues'])
    active_repos = len(activity_data['repositories'])
    
    # Calculate activity frequency
    prs_per_week = (total_prs / days) * 7
    commits_per_week = (total_commits / days) * 7
    reviews_per_week = (total_reviews / days) * 7
    
    # Analyze PR impact
    total_lines_added = sum(pr.get('additions', 0) for pr in activity_data['pull_requests'])
    total_lines_deleted = sum(pr.get('deletions', 0) for pr in activity_data['pull_requests'])
    total_files_changed = sum(pr.get('changed_files', 0) for pr in activity_data['pull_requests'])
    
    # Analyze review quality (check for substantial review comments)
    substantial_reviews = [r for r in activity_data['reviews'] 
                          if len(r.get('body', '')) > 50]  # Reviews with meaningful comments
    
    # Cross-team collaboration (different repositories)
    collaboration_repos = len(set(pr['repository'] for pr in activity_data['pull_requests']) |
                              set(r['repository'] for r in activity_data['reviews']))
    
    # Mentoring indicators (reviews with learning/guidance language)
    mentoring_keywords = ['consider', 'suggest', 'recommend', 'tip', 'best practice', 
                         'alternative', 'might want', 'could improve', 'nit:', 'nitpick']
    mentoring_reviews = []
    for review in activity_data['reviews']:
        body = review.get('body', '').lower()
        if any(keyword in body for keyword in mentoring_keywords):
            mentoring_reviews.append(review)
    
    return {
        'period_summary': {
            'username': username,
            'period_days': days,
            'total_prs': total_prs,
            'total_commits': total_commits,
            'total_reviews': total_reviews,
            'total_issues': total_issues,
            'active_repositories': active_repos,
            'collaboration_repositories': collaboration_repos
        },
        'activity_frequency': {
            'prs_per_week': round(prs_per_week, 1),
            'commits_per_week': round(commits_per_week, 1),
            'reviews_per_week': round(reviews_per_week, 1)
        },
        'impact_metrics': {
            'total_lines_added': total_lines_added,
            'total_lines_deleted': total_lines_deleted,
            'total_files_changed': total_files_changed,
            'average_pr_size': round(total_lines_added / max(total_prs, 1), 1)
        },
        'collaboration_insights': {
            'substantial_reviews': len(substantial_reviews),
            'mentoring_reviews': len(mentoring_reviews),
            'review_engagement_rate': round(len(substantial_reviews) / max(total_reviews, 1) * 100, 1)
        }
    }

def generate_activity_report(activity_data, analysis):
    """Generate a comprehensive GitHub activity report."""
    username = activity_data['username']
    days = activity_data['period_days']
    summary = analysis['period_summary']
    frequency = analysis['activity_frequency'] 
    impact = analysis['impact_metrics']
    collaboration = analysis['collaboration_insights']
    
    report = f"""
# GitHub Activity Report: {username}
**Analysis Period:** {days} days ({activity_data['since_date'][:10]} to present)  
**Organizations:** {', '.join(activity_data['organizations'])}

## Executive Summary

### Key Metrics
- **Pull Requests**: {summary['total_prs']} created
- **Commits**: {summary['total_commits']} authored  
- **Code Reviews**: {summary['total_reviews']} submitted
- **Issues**: {summary['total_issues']} created
- **Active Repositories**: {summary['active_repositories']}
- **Collaboration Scope**: {summary['collaboration_repositories']} repositories

### Activity Frequency
- **PRs per week**: {frequency['prs_per_week']}
- **Commits per week**: {frequency['commits_per_week']}
- **Reviews per week**: {frequency['reviews_per_week']}

### Impact & Quality
- **Lines of code added**: {impact['total_lines_added']:,}
- **Lines of code deleted**: {impact['total_lines_deleted']:,}
- **Files changed**: {impact['total_files_changed']}
- **Average PR size**: {impact['average_pr_size']} lines
- **Substantial reviews**: {collaboration['substantial_reviews']} ({collaboration['review_engagement_rate']}% of reviews)
- **Mentoring reviews**: {collaboration['mentoring_reviews']}

## Timeline View

### Recent Pull Requests
"""
    
    # Add PR timeline
    prs_by_date = sorted(activity_data['pull_requests'], key=lambda x: x['created_at'], reverse=True)
    for pr in prs_by_date[:10]:  # Show latest 10
        created_date = pr['created_at'][:10]
        status_icon = "🟢" if pr['state'] == 'open' else "✅" if pr['merged_at'] else "❌"
        report += f"""
**{created_date}** {status_icon} [{pr['repository']}](#{pr['number']}) - {pr['title']}
- **Impact**: +{pr['additions']} -{pr['deletions']} lines across {pr['changed_files']} files
- **Reviews**: {pr['review_comments']} comments
"""

    report += """
### Recent Code Reviews
"""
    
    # Add review timeline
    reviews_by_date = sorted(activity_data['reviews'], key=lambda x: x['submitted_at'], reverse=True)
    for review in reviews_by_date[:10]:  # Show latest 10
        review_date = review['submitted_at'][:10]
        state_icon = "✅" if review['state'] == 'APPROVED' else "🔄" if review['state'] == 'CHANGES_REQUESTED' else "💭"
        report += f"""
**{review_date}** {state_icon} [{review['repository']}](#{review['pr_number']}) - {review['pr_title']}
- **Review Type**: {review['state']}
- **Comment Length**: {len(review['body'])} characters
"""

    report += """
## Repository Breakdown

### Activity by Repository
"""
    
    # Group activity by repository
    repo_activity = {}
    for pr in activity_data['pull_requests']:
        repo = pr['repository']
        if repo not in repo_activity:
            repo_activity[repo] = {'prs': 0, 'reviews': 0, 'commits': 0}
        repo_activity[repo]['prs'] += 1
    
    for review in activity_data['reviews']:
        repo = review['repository']
        if repo not in repo_activity:
            repo_activity[repo] = {'prs': 0, 'reviews': 0, 'commits': 0}
        repo_activity[repo]['reviews'] += 1
    
    for commit in activity_data['commits']:
        repo = commit['repository']
        if repo not in repo_activity:
            repo_activity[repo] = {'prs': 0, 'reviews': 0, 'commits': 0}
        repo_activity[repo]['commits'] += 1
    
    for repo, activity in sorted(repo_activity.items(), key=lambda x: sum(x[1].values()), reverse=True):
        total_activity = sum(activity.values())
        report += f"""
**{repo}**
- Pull Requests: {activity['prs']}
- Code Reviews: {activity['reviews']}  
- Commits: {activity['commits']}
- **Total Activity**: {total_activity}
"""

    report += """
## Collaboration Insights

### Code Review Engagement
"""
    
    if collaboration['substantial_reviews'] > 0:
        report += f"""
- Provided {collaboration['substantial_reviews']} substantial reviews with detailed feedback
- Review engagement rate: {collaboration['review_engagement_rate']}%
- Mentoring activity: {collaboration['mentoring_reviews']} reviews with guidance/learning focus
"""
    else:
        report += "- Limited detailed review activity in this period"
    
    report += """
### Cross-Team Collaboration
"""
    
    if summary['collaboration_repositories'] > 1:
        report += f"""
- Active across {summary['collaboration_repositories']} different repositories
- Demonstrates cross-team collaboration and broad system knowledge
"""
    else:
        report += "- Focused primarily on single repository/team"
    
    report += """
## Recommendations

### Strengths
"""
    
    strengths = []
    if frequency['prs_per_week'] > 1:
        strengths.append("- **High Development Velocity**: Consistent PR creation rate")
    if collaboration['review_engagement_rate'] > 70:
        strengths.append("- **Quality Code Reviews**: High rate of substantial feedback")
    if collaboration['mentoring_reviews'] > 0:
        strengths.append("- **Mentoring Activity**: Provides guidance and learning opportunities")
    if summary['collaboration_repositories'] > 2:
        strengths.append("- **Cross-Team Collaboration**: Works effectively across multiple repositories")
    if impact['total_lines_added'] > 1000:
        strengths.append("- **Significant Code Contribution**: Substantial development impact")
    
    if strengths:
        report += "\n".join(strengths)
    else:
        report += "- Focus area for growth: Consider increasing development activity or review participation"
    
    report += """

### Development Opportunities
"""
    
    opportunities = []
    if frequency['reviews_per_week'] < 1:
        opportunities.append("- **Increase Code Review Participation**: Consider reviewing more PRs to support team")
    if collaboration['review_engagement_rate'] < 50:
        opportunities.append("- **Enhance Review Quality**: Provide more detailed feedback in reviews")
    if summary['collaboration_repositories'] == 1:
        opportunities.append("- **Cross-Team Engagement**: Explore opportunities in other repositories/teams")
    if frequency['prs_per_week'] < 0.5:
        opportunities.append("- **Development Velocity**: Consider increasing pull request creation frequency")
    
    if opportunities:
        report += "\n".join(opportunities)
    else:
        report += "- Excellent performance across all metrics"
    
    return report

def run_analysis(username, days=14, output_dir="."):
    """Run GitHub activity analysis for specified user and time period."""
    print(f"🔍 Analyzing GitHub activity for: {username}")
    print(f"📅 Time period: {days} days")
    print()
    
    # Collect GitHub activity data
    activity_data = get_github_activity(username, days)
    if not activity_data:
        print("❌ Failed to collect GitHub activity data")
        return None, None
    
    # Analyze the collected data
    analysis = analyze_activity(activity_data)
    
    # Generate comprehensive report
    report = generate_activity_report(activity_data, analysis)
    
    # Save files with current date for uniqueness
    current_date = datetime.now().strftime("%Y%m%d")
    report_filename = f"{output_dir}/{username}_github_activity_report_{current_date}.md"
    raw_data_filename = f"{output_dir}/{username}_github_activity_{current_date}.json"
    
    with open(report_filename, 'w') as f:
        f.write(report)
    
    # Save raw data as JSON for further analysis
    with open(raw_data_filename, 'w') as f:
        json.dump({
            'activity_data': activity_data,
            'analysis': analysis
        }, f, indent=2, default=str)
    
    print(f"✅ Report generated: {report_filename}")
    print(f"💾 Raw data saved: {raw_data_filename}")
    
    return report, analysis

def main():
    """Main execution function for command line usage."""
    print("GitHub Activity Analyzer - Manulife Engineering")
    print("=" * 60)
    
    try:
        # Parse user request
        request_data = parse_user_request()
        username = request_data['username']
        days = request_data['days']
        
        # Run analysis
        report, analysis = run_analysis(username, days)
        
        if report:
            print("\n" + "=" * 60)
            print("COMPREHENSIVE GITHUB ACTIVITY ANALYSIS COMPLETE")
            print("=" * 60)
            print(report)
        
    except ValueError as e:
        print(f"❌ Error: {e}")
        print("\nUsage: python github_activity_analysis.py <username> <days>")
        print("Example: python github_activity_analysis.py peter-vanelli 14")
        sys.exit(1)

if __name__ == "__main__":
    main()
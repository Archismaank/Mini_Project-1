from pydantic import BaseModel

class Contributor(BaseModel):
    user_name : str
    user_id : int
    total_contributions : int

class IssueSummary(BaseModel):
    total_open_issue : int
    key_issue_themes : list[str]

class RepoAnalysis(BaseModel):
    repo_name : str
    stars : int
    forks : int
    language : str
    visibility : str
    description : str
    subscribers_count : int
    top_contributors : list[Contributor]
    issue_summary : IssueSummary
    overall_summary : str
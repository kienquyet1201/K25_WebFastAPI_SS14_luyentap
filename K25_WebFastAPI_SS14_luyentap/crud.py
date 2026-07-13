from sqlalchemy.orm import Session
from sqlalchemy import asc, desc
from models import TeamModel
from schemas import TeamCreate, TeamUpdate

def get_all_teams(db: Session):
    return db.query(TeamModel).all()

def get_team_by_id(db: Session, team_id: int):
    return db.query(TeamModel).filter(TeamModel.id == team_id).first()

def create_team(db: Session, team: TeamCreate):
    new_team = TeamModel(
        country_name=team.country_name,
        coach_name=team.coach_name,
        group_name=team.group_name,
        points=team.points
    )
    db.add(new_team)
    db.commit()
    db.refresh(new_team)
    return new_team

def update_team(db: Session, team_id: int, team_update: TeamUpdate):
    team = db.query(TeamModel).filter(TeamModel.id == team_id).first()
    if team:
        team.country_name = team_update.country_name
        team.coach_name = team_update.coach_name
        team.group_name = team_update.group_name
        team.points = team_update.points
        db.commit()
        db.refresh(team)
    return team

def delete_team(db: Session, team_id: int):
    team = db.query(TeamModel).filter(TeamModel.id == team_id).first()
    if team:
        db.delete(team)
        db.commit()
    return team

def search_teams(db: Session, keyword: str):
    return db.query(TeamModel).filter(TeamModel.group_name.ilike(f"%{keyword}%")).all()

def sort_teams(db: Session, order: str):
    if order == "asc":
        return db.query(TeamModel).order_by(asc(TeamModel.points)).all()
    
    return db.query(TeamModel).order_by(desc(TeamModel.points)).all()
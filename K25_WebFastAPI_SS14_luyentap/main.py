from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import engine, get_db
import models, schemas, crud

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def health_check():
    return {"message": "API quản lý World Cup đang chạy ngon lành!"}

@app.get("/teams/search", response_model=list[schemas.TeamResponse])
def search_teams_api(group_name: str, db: Session = Depends(get_db)):
    return crud.search_teams(db=db, keyword=group_name)

@app.get("/teams/sort", response_model=list[schemas.TeamResponse])
def sort_teams_api(order: str = "desc", db: Session = Depends(get_db)):
    return crud.sort_teams(db=db, order=order)

@app.get("/teams", response_model=list[schemas.TeamResponse])
def get_all_teams_api(db: Session = Depends(get_db)):
    return crud.get_all_teams(db=db)

@app.get("/teams/{team_id}", response_model=schemas.TeamResponse)
def get_team_api(team_id: int, db: Session = Depends(get_db)):
    team = crud.get_team_by_id(db=db, team_id=team_id)
    if not team:
        raise HTTPException(status_code=404, detail="Không tìm thấy đội tuyển")
    return team

@app.post("/teams", response_model=schemas.TeamResponse, status_code=status.HTTP_201_CREATED)
def create_team_api(team: schemas.TeamCreate, db: Session = Depends(get_db)):
    return crud.create_team(db=db, team=team)

@app.put("/teams/{team_id}", response_model=schemas.TeamResponse)
def update_team_api(team_id: int, team: schemas.TeamUpdate, db: Session = Depends(get_db)):
    updated_team = crud.update_team(db=db, team_id=team_id, team_update=team)
    if not updated_team:
        raise HTTPException(status_code=404, detail="Không tìm thấy đội tuyển")
    return updated_team

@app.delete("/teams/{team_id}")
def delete_team_api(team_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_team(db=db, team_id=team_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Không tìm thấy đội tuyển")
    return {"message": "Đã xóa đội tuyển thành công"}
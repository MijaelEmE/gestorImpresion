from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.db.session import get_db
from src.models.config import SystemConfig
from src.schemas.config import ConfigItem, ConfigUpdate

router = APIRouter()

@router.get("/config/{key}", response_model=ConfigItem)
async def get_config(key: str, db: Session = Depends(get_db)):
    config = db.query(SystemConfig).filter(SystemConfig.key == key).first()
    if not config:
        raise HTTPException(status_code=404, detail="Config not found")
    return config

@router.get("/config/all", response_model=list[ConfigItem])
async def get_all_configs(db: Session = Depends(get_db)):
    return db.query(SystemConfig).all()

@router.put("/config/{key}", response_model=ConfigItem)
async def update_config(key: str, config_update: ConfigUpdate, db: Session = Depends(get_db)):
    config = db.query(SystemConfig).filter(SystemConfig.key == key).first()
    if not config:
        config = SystemConfig(key=key, value=config_update.value, description=config_update.description)
        db.add(config)
    else:
        config.value = config_update.value
        if config_update.description is not None:
            config.description = config_update.description
    db.commit()
    db.refresh(config)
    return config

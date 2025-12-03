from sqlalchemy.orm import Session

class Crud:
    def create_record(self, db: Session, model, schema_obj):
        db_obj = model(**schema_obj.dict())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj
    
    def edit_record(self, db: Session, model, record_id, schema_obj):
        db_obj = db.query(model).filter(model.id == record_id).first()
        if not db_obj:
            return None
        for key, value in schema_obj.dict().items():
            setattr(db_obj, key, value)

        db.commit()
        db.refresh(db_obj)
        return db_obj
    
    def read_record(self, db: Session, model, record_id):
        return db.query(model).filter(model.id == record_id).first()
    
    def list_record(self, db: Session, model):
        return db.query(model).all()
    
    def delete_record(self, db: Session, model, record_id):
        db_obj = db.query(model).filter(model.id == record_id).first()
        if not db_obj:
            return None
        db.delete(db_obj)
        db.commit()
        return db_obj
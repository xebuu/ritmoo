import uuid
from pathlib import Path
from db.database import Database
from db.schema import PROFILE_TABLE



class ProfileManager:
    def __init__(self, data_dir:str):
        self.db_path = Path(data_dir) / "ritmoo.db"
        self.db = Database(str(self.db_path))
        self._init_db()
        print(self.db_path)

    def _init_db(self):
        self.db.execute(PROFILE_TABLE)
    
    def is_first_launch(self) -> bool:
        rows = self.db.query("SELECT COUNT (*) AS count FROM users")
        print([dict(r) for r in rows])
        return rows[0]["count"] == 0 
    
    def create_profile(self, display_name: str):
        profile_id = str(uuid.uuid4())
        self.db.execute(
            "INSERT INTO users VALUES (?,?,1)",
            (profile_id, display_name)
        )

    def get_active_profile(self):
        rows = self.db.query(
            "SELECT * FROM users WHERE is_active = 1 LIMIT 1"
        )
        if not rows:
            return None
        return dict(rows[0])

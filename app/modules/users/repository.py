from app.extensions.database import mongo


class UserRepository:
    @property
    def collection(self):
        return mongo.db.users

class User:
    def __init__(self, username, password, email=None, is_admin=False):
        self.username = username
        self.password = password
        self.email = email
        self.is_admin = is_admin

    def __repr__(self):
        return f"<User {self.username}>"

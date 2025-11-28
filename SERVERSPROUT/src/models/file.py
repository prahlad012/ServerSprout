class File:
    def __init__(self, file_id, name, file_type="File", size_kb=0):
        self.file_id = file_id
        self.name = name
        self.file_type = file_type
        self.size_kb = size_kb

    def __repr__(self):
        return f"<File {self.name} ({self.size_kb} KB)>"

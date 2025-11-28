class Domain:
    def __init__(self, domain_id, name, status="Inactive"):
        self.domain_id = domain_id
        self.name = name
        self.status = status
        self.dns_records = []

    def activate(self):
        self.status = "Active"

    def deactivate(self):
        self.status = "Inactive"

    def add_dns_record(self, record):
        self.dns_records.append(record)

    def __repr__(self):
        return f"<Domain {self.name} ({self.status})>"

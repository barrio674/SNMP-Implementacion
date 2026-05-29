class VarBind:
    def __init__(self, oid, name, data_type, access, value):
        self.oid = oid
        self.name = name
        self.data_type = data_type
        self.access = access
        self.value = value

    def to_dict(self):
        return {
            "oid": self.oid,
            "name": self.name,
            "type": self.data_type,
            "access": self.access,
            "value": self.value
        }

    def __str__(self):
        return f"{self.oid} | {self.name} = {self.value}"
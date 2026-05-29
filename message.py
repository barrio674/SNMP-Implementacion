class SNMPPDU:
    def __init__(self, pdu_type, request_id, varbinds=None):
        self.pdu_type = pdu_type
        self.request_id = request_id
        self.error_status = 0
        self.error_index = 0
        self.varbinds = varbinds or []

    def to_dict(self):
        return {
            "type": self.pdu_type,
            "request_id": self.request_id,
            "error_status": self.error_status,
            "error_index": self.error_index,
            "varbinds": [v.to_dict() for v in self.varbinds]
        }


class SNMPMessage:
    def __init__(self, version, credentials, pdu):
        self.version = version
        self.credentials = credentials
        self.pdu = pdu

    def to_dict(self):
        return {
            "version": self.version,
            "credentials": self.credentials,
            "pdu": self.pdu.to_dict()
        }
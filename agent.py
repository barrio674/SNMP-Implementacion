from message import SNMPPDU


class SNMPAgent:
    def __init__(self, device, version="SNMPv2c"):
        self.device = device
        self.version = version

        self.community = "public"

        self.users = {
            "admin": {
                "auth": True,
                "priv": True
            }
        }

    def validate_access(self, credentials):
        if self.version in ["SNMPv1", "SNMPv2c"]:
            return credentials == self.community

        username = credentials.get("username")

        return username in self.users

    def handle_get(self, oid, request_id):
        obj = self.device.mib.get(oid)

        if not obj:
            pdu = SNMPPDU("RESPONSE", request_id)
            pdu.error_status = 1
            return pdu

        return SNMPPDU("RESPONSE", request_id, [obj])

    def handle_get_next(self, oid, request_id):
        obj = self.device.mib.get_next(oid)

        if not obj:
            pdu = SNMPPDU("RESPONSE", request_id)
            pdu.error_status = 1
            return pdu

        return SNMPPDU("RESPONSE", request_id, [obj])

    def handle_get_bulk(self, oid, request_id, amount=3):
        objs = self.device.mib.get_bulk(oid, amount)
        return SNMPPDU("RESPONSE", request_id, objs)

    def handle_set(self, oid, value, request_id):
        success, message = self.device.mib.set_value(oid, value)

        pdu = SNMPPDU("RESPONSE", request_id)

        if not success:
            pdu.error_status = 1

        return pdu

    def send_trap(self, message):
        print("\n[TRAP ENVIADO]")
        print(message)

    def send_inform(self, message):
        print("\n[INFORM ENVIADO]")
        print(message)
        print("Esperando confirmacion del manager...")
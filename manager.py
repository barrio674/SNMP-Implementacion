from message import SNMPMessage


class SNMPManager:
    def __init__(self, name):
        self.name = name
        self.request_id = 1

    def next_request(self):
        current = self.request_id
        self.request_id += 1
        return current

    def get(self, agent, oid, credentials):
        request_id = self.next_request()

        if not agent.validate_access(credentials):
            print("Acceso denegado")
            return

        response = agent.handle_get(oid, request_id)

        message = SNMPMessage(
            agent.version,
            credentials,
            response
        )

        self.show_message(message)

    def get_next(self, agent, oid, credentials):
        request_id = self.next_request()

        if not agent.validate_access(credentials):
            print("Acceso denegado")
            return

        response = agent.handle_get_next(oid, request_id)

        message = SNMPMessage(
            agent.version,
            credentials,
            response
        )

        self.show_message(message)

    def get_bulk(self, agent, oid, credentials, amount=3):
        request_id = self.next_request()

        if not agent.validate_access(credentials):
            print("Acceso denegado")
            return

        response = agent.handle_get_bulk(oid, request_id, amount)

        message = SNMPMessage(
            agent.version,
            credentials,
            response
        )

        self.show_message(message)

    def set(self, agent, oid, value, credentials):
        request_id = self.next_request()

        if not agent.validate_access(credentials):
            print("Acceso denegado")
            return

        response = agent.handle_set(oid, value, request_id)

        message = SNMPMessage(
            agent.version,
            credentials,
            response
        )

        self.show_message(message)

    def show_message(self, message):
        data = message.to_dict()

        print("\n========= SNMP MESSAGE =========")
        print(f"Version: {data['version']}")
        print(f"Credentials: {data['credentials']}")
        print(f"PDU Type: {data['pdu']['type']}")
        print(f"Request ID: {data['pdu']['request_id']}")
        print(f"Error Status: {data['pdu']['error_status']}")

        print("\nVarBinds:")

        for vb in data['pdu']['varbinds']:
            print(vb)
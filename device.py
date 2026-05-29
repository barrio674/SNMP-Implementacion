from mib import MIB


class Device:
    def __init__(self, hostname, device_type, ip):
        self.hostname = hostname
        self.device_type = device_type
        self.ip = ip
        self.mib = MIB()

    def info(self):
        return {
            "hostname": self.hostname,
            "type": self.device_type,
            "ip": self.ip
        }
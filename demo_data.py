from device import Device
from varbind import VarBind


def create_router():
    router = Device("Router-01", "Router", "192.168.1.1")

    router.mib.add_object(
        VarBind(
            "1.3.6.1.2.1.1.5.0",
            "sysName",
            "STRING",
            "READ_WRITE",
            "Router-01"
        )
    )

    router.mib.add_object(
        VarBind(
            "1.3.6.1.2.1.1.3.0",
            "sysUpTime",
            "INTEGER",
            "READ_ONLY",
            5000
        )
    )

    router.mib.add_object(
        VarBind(
            "1.3.6.1.2.1.2.1.0",
            "interfaceStatus",
            "STRING",
            "READ_WRITE",
            "UP"
        )
    )

    return router


def create_switch():
    switch = Device("Switch-01", "Switch", "192.168.1.2")

    switch.mib.add_object(
        VarBind(
            "1.3.6.1.2.1.1.5.0",
            "sysName",
            "STRING",
            "READ_WRITE",
            "Switch-01"
        )
    )

    switch.mib.add_object(
        VarBind(
            "1.3.6.1.2.1.2.2.0",
            "portsActive",
            "INTEGER",
            "READ_ONLY",
            24
        )
    )
    return switch
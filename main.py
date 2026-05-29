from manager import SNMPManager
from agent import SNMPAgent
from demo_data import create_router
from attacks import SNMPAttacks


router = create_router()

agent_v2 = SNMPAgent(router, "SNMPv2c")
manager = SNMPManager("Main-NMS")


while True:
    print("\n===== SNMP SIMULATOR =====")
    print("1. GET")
    print("2. GETNEXT")
    print("3. GETBULK")
    print("4. SET")
    print("5. Mostrar MIB")
    print("6. Simular Trap")
    print("7. Simular Inform")
    print("8. Simular Sniffing")
    print("9. Simular Masquerade")
    print("10. Simular Unauthorized SET")
    print("0. Salir")

    option = input("Opcion: ")

    if option == "1":
        oid = input("OID: ")
        community = input("Community: ")

        manager.get(agent_v2, oid, community)

    elif option == "2":
        oid = input("OID inicial: ")
        community = input("Community: ")

        manager.get_next(agent_v2, oid, community)

    elif option == "3":
        oid = input("OID inicial: ")
        amount = int(input("Cantidad: "))
        community = input("Community: ")

        manager.get_bulk(agent_v2, oid, community, amount)

    elif option == "4":
        oid = input("OID: ")
        value = input("Nuevo valor: ")
        community = input("Community: ")

        manager.set(agent_v2, oid, value, community)

    elif option == "5":
        router.mib.show_all()

    elif option == "6":
        agent_v2.send_trap("Interface GigabitEthernet0/1 DOWN")

    elif option == "7":
        agent_v2.send_inform("Temperature alert")

    elif option == "8":
        from message import SNMPMessage, SNMPPDU

        fake = SNMPMessage(
            "SNMPv2c",
            "public",
            SNMPPDU("GET", 1)
        )

        SNMPAttacks.sniff_community(fake)

    elif option == "9":
        SNMPAttacks.masquerade_attack(agent_v2)

    elif option == "10":
        SNMPAttacks.unauthorized_set(agent_v2)

    elif option == "0":
        break
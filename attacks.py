class SNMPAttacks:

    @staticmethod
    def sniff_community(message):
        print("\n[SNIFFING]")
        print("Community capturada:")
        print(message.credentials)

    @staticmethod
    def masquerade_attack(agent):
        print("\n[MASQUERADE ATTACK]")
        print("Un host se hace pasar por manager")

        fake_community = "public"

        if fake_community == agent.community:
            print("Acceso obtenido")
        else:
            print("Acceso denegado")

    @staticmethod
    def unauthorized_set(agent):
        print("\n[UNAUTHORIZED SET]")

        success, message = agent.device.mib.set_value(
            "1.3.6.1.2.1.2.1.0",
            "DOWN"
        )

        print(message)
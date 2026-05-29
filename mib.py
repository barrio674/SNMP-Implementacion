from varbind import VarBind


class MIB:
    def __init__(self):
        self.objects = {}

    def add_object(self, varbind):
        self.objects[varbind.oid] = varbind

    def get(self, oid):
        return self.objects.get(oid)

    def get_next(self, oid):
        ordered = sorted(self.objects.keys())

        if oid not in ordered:
            return None

        index = ordered.index(oid)

        if index + 1 < len(ordered):
            next_oid = ordered[index + 1]
            return self.objects[next_oid]

        return None

    def get_bulk(self, start_oid, amount=3):
        ordered = sorted(self.objects.keys())

        if start_oid not in ordered:
            return []

        start = ordered.index(start_oid)

        result = []

        for oid in ordered[start:start + amount]:
            result.append(self.objects[oid])

        return result

    def set_value(self, oid, value):
        obj = self.objects.get(oid)

        if not obj:
            return False, "OID no encontrado"

        if obj.access != "READ_WRITE":
            return False, "Objeto de solo lectura"

        obj.value = value
        return True, "Valor actualizado"

    def show_all(self):
        for obj in self.objects.values():
            print(obj)
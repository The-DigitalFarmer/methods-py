from data import catalog


def get_method(tip, metd):
    if tip not in ("-s", "-m"):
        return "Comando no válido, usar '-s' o '-m'"
    elif tip == "-m" and metd in catalog:
        description = catalog[metd][0]
        return  description
    elif tip == "-s":
        key_coincide = []
        for key_methodo, tuple_submet in catalog.items():
            for submet in tuple_submet:
                for met in submet:
                    if met == metd:
                        key_coincide.append(key_methodo)
                        break
        if len(key_coincide) != 0:
            return key_coincide
        else:
            return "Metodo no encontrado"
    else:
        return "Metodo no encontrado"

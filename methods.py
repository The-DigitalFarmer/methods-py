from data import catalog


def get_method(tip, metd):
    if tip not in ("-b", "-e", "buscar", "explicar"):
        return "Comando no válido, usar '-s' o '-m'"
    elif tip in ("-e", "explicar") and metd in catalog:
        description = catalog[metd][0]
        return  description
    elif tip in ("-b", "buscar"):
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

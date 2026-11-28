"""Punto 5. Inferencia mediante encadenamiento hacia adelante."""
from models.logic import match_premises, substitute


def forward_chain(kb):
    """Retorna una tupla con los hechos originales y derivados, sin duplicados.

    Cada ronda usa los hechos disponibles al comenzarla. La base de entrada
    debe conservarse.
    kb.facts contiene objetos Atom; kb.rules contiene objetos Rule con los
    atributos premises y conclusion. Los hechos se comparan directamente.

    Tips:
    - match_premises(regla.premises, hechos) genera (sustitución, hechos usados).
      Si no hay coincidencias, no genera resultados. La sustitución es un
      diccionario, por ejemplo {'?p': 'ana'}.
    - substitute(regla.conclusion, sustitución) retorna un nuevo objeto Atom
      con las variables reemplazadas por los valores de la sustitución.
    """
    hechos_derivados = list(kb.facts)
    while True:
        hechos_ronda = list(hechos_derivados)
        nuevos_hechos = []
        for regla_actual in kb.rules:
            for sustitucion_regla, _ in match_premises(regla_actual.premises, hechos_ronda):
                conclusion_derivada = substitute(regla_actual.conclusion, sustitucion_regla)
                if (conclusion_derivada not in hechos_ronda
                        and conclusion_derivada not in nuevos_hechos):
                    nuevos_hechos.append(conclusion_derivada)
        if not nuevos_hechos:
            return tuple(hechos_derivados)
        hechos_derivados.extend(nuevos_hechos)
    # FIN DEL BLOQUE DEL ESTUDIANTE

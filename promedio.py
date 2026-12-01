def calcular_promedio(numeros):
    """Calcula el promedio de una lista de números.

    Args:
        numeros: Lista de valores numéricos (int o float).

    Returns:
        El promedio como float.

    Raises:
        ValueError: Si la lista está vacía.
    """
    if not numeros:
        raise ValueError("La lista no puede estar vacía.")
    return sum(numeros) / len(numeros)


if __name__ == "__main__":
    notas = [8, 9.5, 7, 10]
    print(f"Promedio: {calcular_promedio(notas):.2f}")  # Promedio: 8.62

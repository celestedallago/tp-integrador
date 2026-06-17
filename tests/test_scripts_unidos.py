from scripts_unidos import (
    ordenar_por_sucursal,
    calcular_totales_producto,
    actualizar_mayor_compra,
    actualizar_menor_compra,
    procesar_sucursal
)


def test_ordenar_por_sucursal():
    datos = [
        ["B", "P1"],
        ["A", "P2"]
    ]

    resultado = ordenar_por_sucursal(datos)

    assert resultado[0][0] == "A"


def test_calcular_totales_producto():
    datos = [
        {'PRSUC': 'A', 'PRCOD': 'P1', 'PRPRE': '10', 'PRCANT': '2'},
        {'PRSUC': 'A', 'PRCOD': 'P1', 'PRPRE': '10', 'PRCANT': '3'}
    ]

    unidades, pesos, _ = calcular_totales_producto(
        datos, 0, 'A', 'P1'
    )

    assert unidades == 6
    assert pesos == 50.0


def test_actualizar_mayor_compra():
    producto, importe = actualizar_mayor_compra(
        "P1", 500, "", -1
    )

    assert producto == "P1"
    assert importe == 500


def test_actualizar_menor_compra():
    producto, importe = actualizar_menor_compra(
        "P2", 100, "", float("inf")
    )

    assert producto == "P2"
    assert importe == 100


def test_procesar_sucursal():
    datos = [
        {'PRSUC': 'A', 'PRCOD': 'P1', 'PRPRE': '10', 'PRCANT': '2'},
        {'PRSUC': 'A', 'PRCOD': 'P1', 'PRPRE': '10', 'PRCANT': '3'}
    ]

    resumen, _ = procesar_sucursal(datos, 0)

    assert resumen["sucursal"] == "A"
    assert resumen["total_unidades"] == 5
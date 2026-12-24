# 16 B-2 · Tablas de trabajo

[Volver al libro](../README.md) · [Excel editable](Libro_Maestro_K_Calculos_16B2.xlsx) · [Tablas y gráficos en PDF](Tablas.pdf)

Las filas proceden de los CSV. Las celdas sin valor se conservan en blanco. El campo segunda solo registra la relectura cuando se solicitó.

## Criterio · 2 filas

[CSV original](Criterio.csv)

| alcance | superada | K1 |
| --- | --- | --- |
| una escena | True | liberar con acuse |
| 100 variaciones | False | conservar |

## Estados · 6 filas

[CSV original](Estados.csv)

| evento | validacion | K1 | K2_pendiente | K4_persistente | acuse |
| --- | --- | --- | --- | --- | --- |
| sin aprender | False | limpiar el departamento | True | False | False |
| fallo de rama aislada | True | limpiar el departamento | True | False | False |
| escritura interrumpida | True | limpiar el departamento | True | False | False |
| guardada sin acuse | True | limpiar el departamento | True | True | False |
| confirmada con obstáculo | True | liberada | True | True | True |
| tarea verificada | True | liberada | False | True | True |

## Mapa · 2 filas

[CSV original](Mapa.csv)

| version | objeto | ambiente | fila | columna | profundidad_m | distancia_m | peso_medido_N | peso_historico_N |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | silla A | Dormitorio 1 | 3 | 3 | 2.0 | 2.01 | 49.05 | 49.05 |
| 2 | silla A | Dormitorio 1 | 3 | 6 | 1.2 | 1.2166 | sin medición nueva | 49.05 |

## Energia · 5 filas

[CSV original](Energia.csv)

| red | fuente_J | reserva_consumida_J | reserva_rama_final_J | uso_J | perdida_J | segundos_sin_servicio |
| --- | --- | --- | --- | --- | --- | --- |
| Normal | 94.012416 | 0.0 | 2.0 | 94.012416 | 0 | 0 |
| Aislada | 92.237442 | 0.0 | 2.0 | 92.237442 | 0 | 60 |
| Enlace alternativo | 92.237442 | 0.0 | 2.0 | 92.237442 | 0 | 60 |
| Reserva local | 92.237442 | 1.774974 | 0.225026 | 94.012416 | 0.0 | 0 |
| Enlace y reserva | 93.737442 | 0.499974 | 1.500026 | 94.012416 | 0.225 | 0 |

## Acoplamiento · 6 filas

[CSV original](Acoplamiento.csv)

| residuo_uV | pulso_uV | tramas | tramas_danadas | bits_erroneos |
| --- | --- | --- | --- | --- |
| 0 | 1000 | 1000 | 0 | 0 |
| 0 | 1850 | 1000 | 0 | 0 |
| 100 | 1000 | 1000 | 20 | 21 |
| 100 | 1850 | 1000 | 0 | 0 |
| 250 | 1000 | 1000 | 851 | 1963 |
| 250 | 1850 | 1000 | 0 | 0 |

## Excepciones · 20 filas

[CSV original](Excepciones.csv)

| semilla | orden | ambiente | fila | columna | votos | segunda | accion | objetivo | correcta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1701 | limpiar el departamento | Dormitorio 2 | 9 | 7 | 4 | 5 | seguir | limpiar | 0 |
| 1705 | limpiar el departamento | Dormitorio 2 | 9 | 7 | 4 | 6 | revisar | limpiar | 0 |
| 1705 | limpiar el departamento | Baño 2 | 9 | 3 | 6 | 4 | revisar | seguir | 0 |
| 1709 | limpiar el departamento | Baño 2 | 7 | 5 | 4 | 6 | revisar | seguir | 0 |
| 1714 | limpiar el departamento | Dormitorio 2 | 9 | 3 | 6 | 4 | revisar | limpiar | 0 |
| 1718 | limpiar el departamento | Cocina pequeña | 3 | 5 | 5 | 5 | revisar | seguir | 0 |
| 1722 | limpiar el departamento | Dormitorio 2 | 9 | 7 | 4 | 5 | seguir | limpiar | 0 |
| 1730 | limpiar el departamento | Dormitorio 2 | 9 | 7 | 4 | 6 | revisar | limpiar | 0 |
| 1732 | limpiar el departamento | Dormitorio 2 | 9 | 7 | 4 | 6 | revisar | limpiar | 0 |
| 1738 | limpiar el departamento | Dormitorio 2 | 9 | 7 | 4 | 6 | revisar | limpiar | 0 |
| 1745 | limpiar el departamento | Baño 2 | 9 | 3 | 6 | 4 | revisar | seguir | 0 |
| 1746 | limpiar el departamento | Baño 2 | 9 | 3 | 6 | 4 | revisar | seguir | 0 |
| 1748 | limpiar el departamento | Sala | 2 | 10 | 5 | 5 | revisar | seguir | 0 |
| 1750 | limpiar el departamento | Dormitorio 2 | 9 | 7 | 4 | 6 | revisar | limpiar | 0 |
| 1773 | limpiar el departamento | Dormitorio 2 | 9 | 7 | 4 | 6 | revisar | limpiar | 0 |
| 1780 | limpiar el departamento | Dormitorio 2 | 9 | 7 | 4 | 6 | revisar | limpiar | 0 |
| 1792 | limpiar el departamento | Baño 2 | 9 | 3 | 6 | 4 | revisar | seguir | 0 |
| 1793 | limpiar el departamento | Dormitorio 2 | 9 | 7 | 4 | 6 | revisar | limpiar | 0 |
| 1795 | limpiar el departamento | Sala | 2 | 10 | 5 | 5 | revisar | seguir | 0 |
| 1796 | limpiar el departamento | Baño 2 | 9 | 3 | 6 | 4 | revisar | seguir | 0 |

## Variaciones · 100 filas

[CSV original](Variaciones.csv)

| semilla | aciertos | pendientes | errores |
| --- | --- | --- | --- |
| 1700 | 500 | 0 | 0 |
| 1701 | 499 | 0 | 1 |
| 1702 | 500 | 0 | 0 |
| 1703 | 500 | 0 | 0 |
| 1704 | 500 | 0 | 0 |
| 1705 | 498 | 2 | 0 |
| 1706 | 500 | 0 | 0 |
| 1707 | 500 | 0 | 0 |
| 1708 | 500 | 0 | 0 |
| 1709 | 499 | 1 | 0 |
| 1710 | 500 | 0 | 0 |
| 1711 | 500 | 0 | 0 |
| 1712 | 500 | 0 | 0 |
| 1713 | 500 | 0 | 0 |
| 1714 | 499 | 1 | 0 |
| 1715 | 500 | 0 | 0 |
| 1716 | 500 | 0 | 0 |
| 1717 | 500 | 0 | 0 |
| 1718 | 499 | 1 | 0 |
| 1719 | 500 | 0 | 0 |
| 1720 | 500 | 0 | 0 |
| 1721 | 500 | 0 | 0 |
| 1722 | 499 | 0 | 1 |
| 1723 | 500 | 0 | 0 |
| 1724 | 500 | 0 | 0 |
| 1725 | 500 | 0 | 0 |
| 1726 | 500 | 0 | 0 |
| 1727 | 500 | 0 | 0 |
| 1728 | 500 | 0 | 0 |
| 1729 | 500 | 0 | 0 |
| 1730 | 499 | 1 | 0 |
| 1731 | 500 | 0 | 0 |
| 1732 | 499 | 1 | 0 |
| 1733 | 500 | 0 | 0 |
| 1734 | 500 | 0 | 0 |
| 1735 | 500 | 0 | 0 |
| 1736 | 500 | 0 | 0 |
| 1737 | 500 | 0 | 0 |
| 1738 | 499 | 1 | 0 |
| 1739 | 500 | 0 | 0 |
| 1740 | 500 | 0 | 0 |
| 1741 | 500 | 0 | 0 |
| 1742 | 500 | 0 | 0 |
| 1743 | 500 | 0 | 0 |
| 1744 | 500 | 0 | 0 |
| 1745 | 499 | 1 | 0 |
| 1746 | 499 | 1 | 0 |
| 1747 | 500 | 0 | 0 |
| 1748 | 499 | 1 | 0 |
| 1749 | 500 | 0 | 0 |
| 1750 | 499 | 1 | 0 |
| 1751 | 500 | 0 | 0 |
| 1752 | 500 | 0 | 0 |
| 1753 | 500 | 0 | 0 |
| 1754 | 500 | 0 | 0 |
| 1755 | 500 | 0 | 0 |
| 1756 | 500 | 0 | 0 |
| 1757 | 500 | 0 | 0 |
| 1758 | 500 | 0 | 0 |
| 1759 | 500 | 0 | 0 |
| 1760 | 500 | 0 | 0 |
| 1761 | 500 | 0 | 0 |
| 1762 | 500 | 0 | 0 |
| 1763 | 500 | 0 | 0 |
| 1764 | 500 | 0 | 0 |
| 1765 | 500 | 0 | 0 |
| 1766 | 500 | 0 | 0 |
| 1767 | 500 | 0 | 0 |
| 1768 | 500 | 0 | 0 |
| 1769 | 500 | 0 | 0 |
| 1770 | 500 | 0 | 0 |
| 1771 | 500 | 0 | 0 |
| 1772 | 500 | 0 | 0 |
| 1773 | 499 | 1 | 0 |
| 1774 | 500 | 0 | 0 |
| 1775 | 500 | 0 | 0 |
| 1776 | 500 | 0 | 0 |
| 1777 | 500 | 0 | 0 |
| 1778 | 500 | 0 | 0 |
| 1779 | 500 | 0 | 0 |
| 1780 | 499 | 1 | 0 |
| 1781 | 500 | 0 | 0 |
| 1782 | 500 | 0 | 0 |
| 1783 | 500 | 0 | 0 |
| 1784 | 500 | 0 | 0 |
| 1785 | 500 | 0 | 0 |
| 1786 | 500 | 0 | 0 |
| 1787 | 500 | 0 | 0 |
| 1788 | 500 | 0 | 0 |
| 1789 | 500 | 0 | 0 |
| 1790 | 500 | 0 | 0 |
| 1791 | 500 | 0 | 0 |
| 1792 | 499 | 1 | 0 |
| 1793 | 499 | 1 | 0 |
| 1794 | 500 | 0 | 0 |
| 1795 | 499 | 1 | 0 |
| 1796 | 499 | 1 | 0 |
| 1797 | 500 | 0 | 0 |
| 1798 | 500 | 0 | 0 |
| 1799 | 500 | 0 | 0 |

## Acciones · 500 filas

[CSV original](Acciones.csv)

### Filas 1 a 100

| orden | ambiente | fila | columna | votos | segunda | accion | objetivo | correcta | inicial |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| limpiar el departamento | Dormitorio 2 | 1 | 1 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 1 | 2 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 1 | 3 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 1 | 4 | 4 | 0 | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 1 | 5 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 1 | 6 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 1 | 7 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 1 | 8 | 4 | 2 | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 1 | 9 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 1 | 10 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 2 | 1 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 2 | 2 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 2 | 3 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 2 | 4 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 2 | 5 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 2 | 6 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 2 | 7 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 2 | 8 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 2 | 9 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 2 | 10 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 3 | 1 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 3 | 2 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 3 | 3 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 3 | 4 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 3 | 5 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 3 | 6 | 7 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 3 | 7 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 3 | 8 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 3 | 9 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 3 | 10 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 4 | 1 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 4 | 2 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 4 | 3 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 4 | 4 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 4 | 5 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 4 | 6 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 4 | 7 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 4 | 8 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 4 | 9 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 4 | 10 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 5 | 1 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 5 | 2 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 5 | 3 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 5 | 4 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 5 | 5 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 5 | 6 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 5 | 7 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 5 | 8 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 5 | 9 | 4 | 1 | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 5 | 10 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 6 | 1 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 6 | 2 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 6 | 3 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 6 | 4 | 4 | 1 | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 6 | 5 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 6 | 6 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 6 | 7 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 6 | 8 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 6 | 9 | 4 | 2 | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 6 | 10 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 7 | 1 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 7 | 2 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 7 | 3 | 7 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 7 | 4 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 7 | 5 | 7 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 7 | 6 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 7 | 7 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 7 | 8 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 7 | 9 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 7 | 10 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 8 | 1 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 8 | 2 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 8 | 3 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 8 | 4 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 8 | 5 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 8 | 6 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 8 | 7 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 8 | 8 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 8 | 9 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 8 | 10 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 9 | 1 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 9 | 2 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 9 | 3 | 6 | 8 | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 9 | 4 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 9 | 5 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 9 | 6 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 9 | 7 | 4 | 9 | limpiar | limpiar | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 9 | 8 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 9 | 9 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 9 | 10 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 10 | 1 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 10 | 2 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 10 | 3 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 10 | 4 | 4 | 2 | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 10 | 5 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 10 | 6 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 10 | 7 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Dormitorio 2 | 10 | 8 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 10 | 9 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Dormitorio 2 | 10 | 10 | 0 |  | seguir | seguir | 1 | seguir |

### Filas 101 a 200

| orden | ambiente | fila | columna | votos | segunda | accion | objetivo | correcta | inicial |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| limpiar el departamento | Sala | 1 | 1 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 1 | 2 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 1 | 3 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 1 | 4 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 1 | 5 | 7 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Sala | 1 | 6 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 1 | 7 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 1 | 8 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Sala | 1 | 9 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Sala | 1 | 10 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 2 | 1 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 2 | 2 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 2 | 3 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Sala | 2 | 4 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 2 | 5 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Sala | 2 | 6 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 2 | 7 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 2 | 8 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 2 | 9 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 2 | 10 | 5 | 2 | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 3 | 1 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 3 | 2 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 3 | 3 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 3 | 4 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 3 | 5 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 3 | 6 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 3 | 7 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 3 | 8 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 3 | 9 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 3 | 10 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 4 | 1 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 4 | 2 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Sala | 4 | 3 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 4 | 4 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 4 | 5 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 4 | 6 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 4 | 7 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 4 | 8 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Sala | 4 | 9 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 4 | 10 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Sala | 5 | 1 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Sala | 5 | 2 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 5 | 3 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 5 | 4 | 6 | 9 | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Sala | 5 | 5 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 5 | 6 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 5 | 7 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 5 | 8 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 5 | 9 | 10 |  | aplazar | aplazar | 1 | aplazar |
| limpiar el departamento | Sala | 5 | 10 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 6 | 1 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Sala | 6 | 2 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 6 | 3 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 6 | 4 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 6 | 5 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 6 | 6 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 6 | 7 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 6 | 8 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 6 | 9 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Sala | 6 | 10 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 7 | 1 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 7 | 2 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 7 | 3 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Sala | 7 | 4 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Sala | 7 | 5 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 7 | 6 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 7 | 7 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Sala | 7 | 8 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 7 | 9 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 7 | 10 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 8 | 1 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Sala | 8 | 2 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 8 | 3 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 8 | 4 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 8 | 5 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Sala | 8 | 6 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Sala | 8 | 7 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 8 | 8 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 8 | 9 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Sala | 8 | 10 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 9 | 1 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 9 | 2 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 9 | 3 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 9 | 4 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 9 | 5 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Sala | 9 | 6 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Sala | 9 | 7 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Sala | 9 | 8 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Sala | 9 | 9 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 9 | 10 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Sala | 10 | 1 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 10 | 2 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Sala | 10 | 3 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Sala | 10 | 4 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 10 | 5 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 10 | 6 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 10 | 7 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 10 | 8 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 10 | 9 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Sala | 10 | 10 | 7 |  | limpiar | limpiar | 1 | limpiar |

### Filas 201 a 300

| orden | ambiente | fila | columna | votos | segunda | accion | objetivo | correcta | inicial |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| limpiar el departamento | Cocina pequeña | 1 | 1 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 1 | 2 | 6 | 5 | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 1 | 3 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 1 | 4 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 1 | 5 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 1 | 6 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 1 | 7 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 1 | 8 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 1 | 9 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 1 | 10 | 7 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 2 | 1 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 2 | 2 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 2 | 3 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 2 | 4 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 2 | 5 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 2 | 6 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 2 | 7 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 2 | 8 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 2 | 9 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 2 | 10 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 3 | 1 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 3 | 2 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 3 | 3 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 3 | 4 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 3 | 5 | 5 | 0 | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 3 | 6 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 3 | 7 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 3 | 8 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 3 | 9 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 3 | 10 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 4 | 1 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 4 | 2 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 4 | 3 | 7 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 4 | 4 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 4 | 5 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 4 | 6 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 4 | 7 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 4 | 8 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 4 | 9 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 4 | 10 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 5 | 1 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 5 | 2 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 5 | 3 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 5 | 4 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 5 | 5 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 5 | 6 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 5 | 7 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 5 | 8 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 5 | 9 | 7 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 5 | 10 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 6 | 1 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 6 | 2 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 6 | 3 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 6 | 4 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 6 | 5 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 6 | 6 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 6 | 7 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 6 | 8 | 4 | 2 | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 6 | 9 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 6 | 10 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 7 | 1 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 7 | 2 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 7 | 3 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 7 | 4 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 7 | 5 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 7 | 6 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 7 | 7 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 7 | 8 | 7 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 7 | 9 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 7 | 10 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 8 | 1 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 8 | 2 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 8 | 3 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 8 | 4 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 8 | 5 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 8 | 6 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 8 | 7 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 8 | 8 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 8 | 9 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 8 | 10 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 9 | 1 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 9 | 2 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 9 | 3 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 9 | 4 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 9 | 5 | 10 |  | aplazar | aplazar | 1 | aplazar |
| limpiar el departamento | Cocina pequeña | 9 | 6 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 9 | 7 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 9 | 8 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 9 | 9 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 9 | 10 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 10 | 1 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 10 | 2 | 5 | 9 | limpiar | limpiar | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 10 | 3 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 10 | 4 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 10 | 5 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 10 | 6 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 10 | 7 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Cocina pequeña | 10 | 8 | 6 | 8 | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 10 | 9 | 7 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Cocina pequeña | 10 | 10 | 7 |  | limpiar | limpiar | 1 | limpiar |

### Filas 301 a 400

| orden | ambiente | fila | columna | votos | segunda | accion | objetivo | correcta | inicial |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| limpiar el departamento | Baño 1 | 1 | 1 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 1 | 2 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 1 | 3 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 1 | 4 | 7 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 1 | 5 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 1 | 6 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 1 | 7 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 1 | 8 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 1 | 9 | 7 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 1 | 10 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 2 | 1 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 2 | 2 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 2 | 3 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 2 | 4 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 2 | 5 | 4 | 3 | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 2 | 6 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 2 | 7 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 2 | 8 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 2 | 9 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 2 | 10 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 3 | 1 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 3 | 2 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 3 | 3 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 3 | 4 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 3 | 5 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 3 | 6 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 3 | 7 | 7 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 3 | 8 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 3 | 9 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 3 | 10 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 4 | 1 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 4 | 2 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 4 | 3 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 4 | 4 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 4 | 5 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 4 | 6 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 4 | 7 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 4 | 8 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 4 | 9 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 4 | 10 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 5 | 1 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 5 | 2 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 5 | 3 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 5 | 4 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 5 | 5 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 5 | 6 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 5 | 7 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 5 | 8 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 5 | 9 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 5 | 10 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 6 | 1 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 6 | 2 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 6 | 3 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 6 | 4 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 6 | 5 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 6 | 6 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 6 | 7 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 6 | 8 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 6 | 9 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 6 | 10 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 7 | 1 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 7 | 2 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 7 | 3 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 7 | 4 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 7 | 5 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 7 | 6 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 7 | 7 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 7 | 8 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 7 | 9 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 7 | 10 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 8 | 1 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 8 | 2 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 8 | 3 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 8 | 4 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 8 | 5 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 8 | 6 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 8 | 7 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 8 | 8 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 8 | 9 | 4 | 1 | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 8 | 10 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 9 | 1 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 9 | 2 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 9 | 3 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 9 | 4 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 9 | 5 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 9 | 6 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 9 | 7 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 9 | 8 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 9 | 9 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 9 | 10 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 10 | 1 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 10 | 2 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 10 | 3 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 10 | 4 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 10 | 5 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 10 | 6 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 10 | 7 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 10 | 8 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 1 | 10 | 9 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 1 | 10 | 10 | 0 |  | seguir | seguir | 1 | seguir |

### Filas 401 a 500

| orden | ambiente | fila | columna | votos | segunda | accion | objetivo | correcta | inicial |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| limpiar el departamento | Baño 2 | 1 | 1 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 1 | 2 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 1 | 3 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 1 | 4 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 1 | 5 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 1 | 6 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 1 | 7 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 1 | 8 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 1 | 9 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 1 | 10 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 2 | 1 | 7 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 2 | 2 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 2 | 3 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 2 | 4 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 2 | 5 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 2 | 6 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 2 | 7 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 2 | 8 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 2 | 9 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 2 | 10 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 3 | 1 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 3 | 2 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 3 | 3 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 3 | 4 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 3 | 5 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 3 | 6 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 3 | 7 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 3 | 8 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 3 | 9 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 3 | 10 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 4 | 1 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 4 | 2 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 4 | 3 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 4 | 4 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 4 | 5 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 4 | 6 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 4 | 7 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 4 | 8 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 4 | 9 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 4 | 10 | 4 | 1 | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 5 | 1 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 5 | 2 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 5 | 3 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 5 | 4 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 5 | 5 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 5 | 6 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 5 | 7 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 5 | 8 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 5 | 9 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 5 | 10 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 6 | 1 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 6 | 2 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 6 | 3 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 6 | 4 | 7 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 6 | 5 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 6 | 6 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 6 | 7 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 6 | 8 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 6 | 9 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 6 | 10 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 7 | 1 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 7 | 2 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 7 | 3 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 7 | 4 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 7 | 5 | 4 | 1 | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 7 | 6 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 7 | 7 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 7 | 8 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 7 | 9 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 7 | 10 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 8 | 1 | 7 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 8 | 2 | 6 | 9 | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 8 | 3 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 8 | 4 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 8 | 5 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 8 | 6 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 8 | 7 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 8 | 8 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 8 | 9 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 8 | 10 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 9 | 1 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 9 | 2 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 9 | 3 | 6 | 2 | seguir | seguir | 1 | limpiar |
| limpiar el departamento | Baño 2 | 9 | 4 | 7 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 9 | 5 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 9 | 6 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 9 | 7 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 9 | 8 | 4 | 1 | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 9 | 9 | 3 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 9 | 10 | 9 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 10 | 1 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 10 | 2 | 1 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 10 | 3 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 10 | 4 | 10 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 10 | 5 | 7 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 10 | 6 | 0 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 10 | 7 | 2 |  | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 10 | 8 | 4 | 4 | seguir | seguir | 1 | seguir |
| limpiar el departamento | Baño 2 | 10 | 9 | 8 |  | limpiar | limpiar | 1 | limpiar |
| limpiar el departamento | Baño 2 | 10 | 10 | 1 |  | seguir | seguir | 1 | seguir |

## local · 1800 filas

[CSV original](local.csv)

### Filas 1 a 100

| orden_en_curso | pasada | etapa | ambiente | ruta | fila | columna | grupo_P1 | neurona_P2 | votos | obstaculo | detectado | accion | sucia_antes | sucia_despues | fila_lista |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 1 | 1 | 1 | K1N1G1S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 1 | 2 | 2 | K1N2G1S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 1 | 3 | 3 | K1N3G1S1P2EI | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 1 | 4 | 4 | K1N4G1S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 1 | 5 | 5 | K1N5G1S1P2EI | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 1 | 6 | 6 | K1N6G1S1P2EI | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 1 | 7 | 7 | K1N7G1S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 1 | 8 | 8 | K1N8G1S1P2EI | 7 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 1 | 9 | 9 | K1N9G1S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 1 | 10 | 10 | K1N10G1S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 2 | 1 | 11 | K1N1G2S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 2 | 2 | 12 | K1N2G2S1P2EI | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 2 | 3 | 13 | K1N3G2S1P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 2 | 4 | 14 | K1N4G2S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 2 | 5 | 15 | K1N5G2S1P2EI | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 2 | 6 | 16 | K1N6G2S1P2EI | 4 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 2 | 7 | 17 | K1N7G2S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 2 | 8 | 18 | K1N8G2S1P2EI | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 2 | 9 | 19 | K1N9G2S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 2 | 10 | 20 | K1N10G2S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 3 | 1 | 21 | K1N1G3S1P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 3 | 2 | 22 | K1N2G3S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 3 | 3 | 23 | K1N3G3S1P2EI | 8 | 1 | 1 | Bloqueada | 1 | 1 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 3 | 4 | 24 | K1N4G3S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 3 | 5 | 25 | K1N5G3S1P2EI | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 3 | 6 | 26 | K1N6G3S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 3 | 7 | 27 | K1N7G3S1P2EI | 5 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 3 | 8 | 28 | K1N8G3S1P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 3 | 9 | 29 | K1N9G3S1P2EI | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 3 | 10 | 30 | K1N10G3S1P2EI | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 4 | 1 | 31 | K1N1G4S1P2EI | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 4 | 2 | 32 | K1N2G4S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 4 | 3 | 33 | K1N3G4S1P2EI | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 4 | 4 | 34 | K1N4G4S1P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 4 | 5 | 35 | K1N5G4S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 4 | 6 | 36 | K1N6G4S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 4 | 7 | 37 | K1N7G4S1P2EI | 7 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 4 | 8 | 38 | K1N8G4S1P2EI | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 4 | 9 | 39 | K1N9G4S1P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 4 | 10 | 40 | K1N10G4S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 5 | 1 | 41 | K1N1G5S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 5 | 2 | 42 | K1N2G5S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 5 | 3 | 43 | K1N3G5S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 5 | 4 | 44 | K1N4G5S1P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 5 | 5 | 45 | K1N5G5S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 5 | 6 | 46 | K1N6G5S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 5 | 7 | 47 | K1N7G5S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 5 | 8 | 48 | K1N8G5S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 5 | 9 | 49 | K1N9G5S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 5 | 10 | 50 | K1N10G5S1P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 6 | 1 | 51 | K1N1G6S1P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 6 | 2 | 52 | K1N2G6S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 6 | 3 | 53 | K1N3G6S1P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 6 | 4 | 54 | K1N4G6S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 6 | 5 | 55 | K1N5G6S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 6 | 6 | 56 | K1N6G6S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 6 | 7 | 57 | K1N7G6S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 6 | 8 | 58 | K1N8G6S1P2EI | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 6 | 9 | 59 | K1N9G6S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 6 | 10 | 60 | K1N10G6S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 7 | 1 | 61 | K1N1G7S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 7 | 2 | 62 | K1N2G7S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 7 | 3 | 63 | K1N3G7S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 7 | 4 | 64 | K1N4G7S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 7 | 5 | 65 | K1N5G7S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 7 | 6 | 66 | K1N6G7S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 7 | 7 | 67 | K1N7G7S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 7 | 8 | 68 | K1N8G7S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 7 | 9 | 69 | K1N9G7S1P2EI | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 7 | 10 | 70 | K1N10G7S1P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 8 | 1 | 71 | K1N1G8S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 8 | 2 | 72 | K1N2G8S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 8 | 3 | 73 | K1N3G8S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 8 | 4 | 74 | K1N4G8S1P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 8 | 5 | 75 | K1N5G8S1P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 8 | 6 | 76 | K1N6G8S1P2EI | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 8 | 7 | 77 | K1N7G8S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 8 | 8 | 78 | K1N8G8S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 8 | 9 | 79 | K1N9G8S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 8 | 10 | 80 | K1N10G8S1P2EI | 7 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 9 | 1 | 81 | K1N1G9S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 9 | 2 | 82 | K1N2G9S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 9 | 3 | 83 | K1N3G9S1P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 9 | 4 | 84 | K1N4G9S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 9 | 5 | 85 | K1N5G9S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 9 | 6 | 86 | K1N6G9S1P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 9 | 7 | 87 | K1N7G9S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 9 | 8 | 88 | K1N8G9S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 9 | 9 | 89 | K1N9G9S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 9 | 10 | 90 | K1N10G9S1P2EI | 7 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 10 | 1 | 91 | K1N1G10S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 10 | 2 | 92 | K1N2G10S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 10 | 3 | 93 | K1N3G10S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 10 | 4 | 94 | K1N4G10S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 10 | 5 | 95 | K1N5G10S1P2EI | 4 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 10 | 6 | 96 | K1N6G10S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 10 | 7 | 97 | K1N7G10S1P2EI | 6 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 10 | 8 | 98 | K1N8G10S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 10 | 9 | 99 | K1N9G10S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 1 | S1EI | 10 | 10 | 100 | K1N10G10S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |

### Filas 101 a 200

| orden_en_curso | pasada | etapa | ambiente | ruta | fila | columna | grupo_P1 | neurona_P2 | votos | obstaculo | detectado | accion | sucia_antes | sucia_despues | fila_lista |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 1 | 1 | 1 | K1N1G1S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 1 | 2 | 2 | K1N2G1S2P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 1 | 3 | 3 | K1N3G1S2P2EI | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 1 | 4 | 4 | K1N4G1S2P2EI | 4 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 1 | 5 | 5 | K1N5G1S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 1 | 6 | 6 | K1N6G1S2P2EI | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 1 | 7 | 7 | K1N7G1S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 1 | 8 | 8 | K1N8G1S2P2EI | 4 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 1 | 9 | 9 | K1N9G1S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 1 | 10 | 10 | K1N10G1S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 2 | 1 | 11 | K1N1G2S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 2 | 2 | 12 | K1N2G2S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 2 | 3 | 13 | K1N3G2S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 2 | 4 | 14 | K1N4G2S2P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 2 | 5 | 15 | K1N5G2S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 2 | 6 | 16 | K1N6G2S2P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 2 | 7 | 17 | K1N7G2S2P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 2 | 8 | 18 | K1N8G2S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 2 | 9 | 19 | K1N9G2S2P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 2 | 10 | 20 | K1N10G2S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 3 | 1 | 21 | K1N1G3S2P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 3 | 2 | 22 | K1N2G3S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 3 | 3 | 23 | K1N3G3S2P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 3 | 4 | 24 | K1N4G3S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 3 | 5 | 25 | K1N5G3S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 3 | 6 | 26 | K1N6G3S2P2EI | 7 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 3 | 7 | 27 | K1N7G3S2P2EI | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 3 | 8 | 28 | K1N8G3S2P2EI | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 3 | 9 | 29 | K1N9G3S2P2EI | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 3 | 10 | 30 | K1N10G3S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 4 | 1 | 31 | K1N1G4S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 4 | 2 | 32 | K1N2G4S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 4 | 3 | 33 | K1N3G4S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 4 | 4 | 34 | K1N4G4S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 4 | 5 | 35 | K1N5G4S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 4 | 6 | 36 | K1N6G4S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 4 | 7 | 37 | K1N7G4S2P2EI | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 4 | 8 | 38 | K1N8G4S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 4 | 9 | 39 | K1N9G4S2P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 4 | 10 | 40 | K1N10G4S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 5 | 1 | 41 | K1N1G5S2P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 5 | 2 | 42 | K1N2G5S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 5 | 3 | 43 | K1N3G5S2P2EI | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 5 | 4 | 44 | K1N4G5S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 5 | 5 | 45 | K1N5G5S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 5 | 6 | 46 | K1N6G5S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 5 | 7 | 47 | K1N7G5S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 5 | 8 | 48 | K1N8G5S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 5 | 9 | 49 | K1N9G5S2P2EI | 4 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 5 | 10 | 50 | K1N10G5S2P2EI | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 6 | 1 | 51 | K1N1G6S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 6 | 2 | 52 | K1N2G6S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 6 | 3 | 53 | K1N3G6S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 6 | 4 | 54 | K1N4G6S2P2EI | 4 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 6 | 5 | 55 | K1N5G6S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 6 | 6 | 56 | K1N6G6S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 6 | 7 | 57 | K1N7G6S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 6 | 8 | 58 | K1N8G6S2P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 6 | 9 | 59 | K1N9G6S2P2EI | 4 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 6 | 10 | 60 | K1N10G6S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 7 | 1 | 61 | K1N1G7S2P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 7 | 2 | 62 | K1N2G7S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 7 | 3 | 63 | K1N3G7S2P2EI | 7 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 7 | 4 | 64 | K1N4G7S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 7 | 5 | 65 | K1N5G7S2P2EI | 7 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 7 | 6 | 66 | K1N6G7S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 7 | 7 | 67 | K1N7G7S2P2EI | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 7 | 8 | 68 | K1N8G7S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 7 | 9 | 69 | K1N9G7S2P2EI | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 7 | 10 | 70 | K1N10G7S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 8 | 1 | 71 | K1N1G8S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 8 | 2 | 72 | K1N2G8S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 8 | 3 | 73 | K1N3G8S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 8 | 4 | 74 | K1N4G8S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 8 | 5 | 75 | K1N5G8S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 8 | 6 | 76 | K1N6G8S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 8 | 7 | 77 | K1N7G8S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 8 | 8 | 78 | K1N8G8S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 8 | 9 | 79 | K1N9G8S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 8 | 10 | 80 | K1N10G8S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 9 | 1 | 81 | K1N1G9S2P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 9 | 2 | 82 | K1N2G9S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 9 | 3 | 83 | K1N3G9S2P2EI | 6 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 9 | 4 | 84 | K1N4G9S2P2EI | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 9 | 5 | 85 | K1N5G9S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 9 | 6 | 86 | K1N6G9S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 9 | 7 | 87 | K1N7G9S2P2EI | 4 | 0 | 0 | Observar | 1 | 1 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 9 | 8 | 88 | K1N8G9S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 9 | 9 | 89 | K1N9G9S2P2EI | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 9 | 10 | 90 | K1N10G9S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 10 | 1 | 91 | K1N1G10S2P2EI | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 10 | 2 | 92 | K1N2G10S2P2EI | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 10 | 3 | 93 | K1N3G10S2P2EI | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 10 | 4 | 94 | K1N4G10S2P2EI | 4 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 10 | 5 | 95 | K1N5G10S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 10 | 6 | 96 | K1N6G10S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 10 | 7 | 97 | K1N7G10S2P2EI | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 10 | 8 | 98 | K1N8G10S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 10 | 9 | 99 | K1N9G10S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Dormitorio 2 | S2EI | 10 | 10 | 100 | K1N10G10S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |

### Filas 201 a 300

| orden_en_curso | pasada | etapa | ambiente | ruta | fila | columna | grupo_P1 | neurona_P2 | votos | obstaculo | detectado | accion | sucia_antes | sucia_despues | fila_lista |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 1 | 1 | 1 | K1N1G1S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 1 | 2 | 2 | K1N2G1S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 1 | 3 | 3 | K1N3G1S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 1 | 4 | 4 | K1N4G1S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 1 | 5 | 5 | K1N5G1S3P2EI | 7 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 1 | 6 | 6 | K1N6G1S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 1 | 7 | 7 | K1N7G1S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 1 | 8 | 8 | K1N8G1S3P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 1 | 9 | 9 | K1N9G1S3P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 1 | 10 | 10 | K1N10G1S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 2 | 1 | 11 | K1N1G2S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 2 | 2 | 12 | K1N2G2S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 2 | 3 | 13 | K1N3G2S3P2EI | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 2 | 4 | 14 | K1N4G2S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 2 | 5 | 15 | K1N5G2S3P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 2 | 6 | 16 | K1N6G2S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 2 | 7 | 17 | K1N7G2S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 2 | 8 | 18 | K1N8G2S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 2 | 9 | 19 | K1N9G2S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 2 | 10 | 20 | K1N10G2S3P2EI | 5 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 3 | 1 | 21 | K1N1G3S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 3 | 2 | 22 | K1N2G3S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 3 | 3 | 23 | K1N3G3S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 3 | 4 | 24 | K1N4G3S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 3 | 5 | 25 | K1N5G3S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 3 | 6 | 26 | K1N6G3S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 3 | 7 | 27 | K1N7G3S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 3 | 8 | 28 | K1N8G3S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 3 | 9 | 29 | K1N9G3S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 3 | 10 | 30 | K1N10G3S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 4 | 1 | 31 | K1N1G4S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 4 | 2 | 32 | K1N2G4S3P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 4 | 3 | 33 | K1N3G4S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 4 | 4 | 34 | K1N4G4S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 4 | 5 | 35 | K1N5G4S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 4 | 6 | 36 | K1N6G4S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 4 | 7 | 37 | K1N7G4S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 4 | 8 | 38 | K1N8G4S3P2EI | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 4 | 9 | 39 | K1N9G4S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 4 | 10 | 40 | K1N10G4S3P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 5 | 1 | 41 | K1N1G5S3P2EI | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 5 | 2 | 42 | K1N2G5S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 5 | 3 | 43 | K1N3G5S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 5 | 4 | 44 | K1N4G5S3P2EI | 6 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 5 | 5 | 45 | K1N5G5S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 5 | 6 | 46 | K1N6G5S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 5 | 7 | 47 | K1N7G5S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 5 | 8 | 48 | K1N8G5S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 5 | 9 | 49 | K1N9G5S3P2EI | 10 | 1 | 1 | Bloqueada | 1 | 1 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 5 | 10 | 50 | K1N10G5S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 6 | 1 | 51 | K1N1G6S3P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 6 | 2 | 52 | K1N2G6S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 6 | 3 | 53 | K1N3G6S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 6 | 4 | 54 | K1N4G6S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 6 | 5 | 55 | K1N5G6S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 6 | 6 | 56 | K1N6G6S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 6 | 7 | 57 | K1N7G6S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 6 | 8 | 58 | K1N8G6S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 6 | 9 | 59 | K1N9G6S3P2EI | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 6 | 10 | 60 | K1N10G6S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 7 | 1 | 61 | K1N1G7S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 7 | 2 | 62 | K1N2G7S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 7 | 3 | 63 | K1N3G7S3P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 7 | 4 | 64 | K1N4G7S3P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 7 | 5 | 65 | K1N5G7S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 7 | 6 | 66 | K1N6G7S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 7 | 7 | 67 | K1N7G7S3P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 7 | 8 | 68 | K1N8G7S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 7 | 9 | 69 | K1N9G7S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 7 | 10 | 70 | K1N10G7S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 8 | 1 | 71 | K1N1G8S3P2EI | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 8 | 2 | 72 | K1N2G8S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 8 | 3 | 73 | K1N3G8S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 8 | 4 | 74 | K1N4G8S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 8 | 5 | 75 | K1N5G8S3P2EI | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 8 | 6 | 76 | K1N6G8S3P2EI | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 8 | 7 | 77 | K1N7G8S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 8 | 8 | 78 | K1N8G8S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 8 | 9 | 79 | K1N9G8S3P2EI | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 8 | 10 | 80 | K1N10G8S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 9 | 1 | 81 | K1N1G9S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 9 | 2 | 82 | K1N2G9S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 9 | 3 | 83 | K1N3G9S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 9 | 4 | 84 | K1N4G9S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 9 | 5 | 85 | K1N5G9S3P2EI | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 9 | 6 | 86 | K1N6G9S3P2EI | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 9 | 7 | 87 | K1N7G9S3P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 9 | 8 | 88 | K1N8G9S3P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 9 | 9 | 89 | K1N9G9S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 9 | 10 | 90 | K1N10G9S3P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 10 | 1 | 91 | K1N1G10S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 10 | 2 | 92 | K1N2G10S3P2EI | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 10 | 3 | 93 | K1N3G10S3P2EI | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 10 | 4 | 94 | K1N4G10S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 10 | 5 | 95 | K1N5G10S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 10 | 6 | 96 | K1N6G10S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 10 | 7 | 97 | K1N7G10S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 10 | 8 | 98 | K1N8G10S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 10 | 9 | 99 | K1N9G10S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Sala | S3EI | 10 | 10 | 100 | K1N10G10S3P2EI | 7 | 0 | 1 | Limpiar | 1 | 0 | 0 |

### Filas 301 a 400

| orden_en_curso | pasada | etapa | ambiente | ruta | fila | columna | grupo_P1 | neurona_P2 | votos | obstaculo | detectado | accion | sucia_antes | sucia_despues | fila_lista |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 1 | 1 | 1 | K1N1G1S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 1 | 2 | 2 | K1N2G1S1P2ED | 6 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 1 | 3 | 3 | K1N3G1S1P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 1 | 4 | 4 | K1N4G1S1P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 1 | 5 | 5 | K1N5G1S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 1 | 6 | 6 | K1N6G1S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 1 | 7 | 7 | K1N7G1S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 1 | 8 | 8 | K1N8G1S1P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 1 | 9 | 9 | K1N9G1S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 1 | 10 | 10 | K1N10G1S1P2ED | 7 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 2 | 1 | 11 | K1N1G2S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 2 | 2 | 12 | K1N2G2S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 2 | 3 | 13 | K1N3G2S1P2ED | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 2 | 4 | 14 | K1N4G2S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 2 | 5 | 15 | K1N5G2S1P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 2 | 6 | 16 | K1N6G2S1P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 2 | 7 | 17 | K1N7G2S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 2 | 8 | 18 | K1N8G2S1P2ED | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 2 | 9 | 19 | K1N9G2S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 2 | 10 | 20 | K1N10G2S1P2ED | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 3 | 1 | 21 | K1N1G3S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 3 | 2 | 22 | K1N2G3S1P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 3 | 3 | 23 | K1N3G3S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 3 | 4 | 24 | K1N4G3S1P2ED | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 3 | 5 | 25 | K1N5G3S1P2ED | 5 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 3 | 6 | 26 | K1N6G3S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 3 | 7 | 27 | K1N7G3S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 3 | 8 | 28 | K1N8G3S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 3 | 9 | 29 | K1N9G3S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 3 | 10 | 30 | K1N10G3S1P2ED | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 4 | 1 | 31 | K1N1G4S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 4 | 2 | 32 | K1N2G4S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 4 | 3 | 33 | K1N3G4S1P2ED | 7 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 4 | 4 | 34 | K1N4G4S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 4 | 5 | 35 | K1N5G4S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 4 | 6 | 36 | K1N6G4S1P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 4 | 7 | 37 | K1N7G4S1P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 4 | 8 | 38 | K1N8G4S1P2ED | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 4 | 9 | 39 | K1N9G4S1P2ED | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 4 | 10 | 40 | K1N10G4S1P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 5 | 1 | 41 | K1N1G5S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 5 | 2 | 42 | K1N2G5S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 5 | 3 | 43 | K1N3G5S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 5 | 4 | 44 | K1N4G5S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 5 | 5 | 45 | K1N5G5S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 5 | 6 | 46 | K1N6G5S1P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 5 | 7 | 47 | K1N7G5S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 5 | 8 | 48 | K1N8G5S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 5 | 9 | 49 | K1N9G5S1P2ED | 7 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 5 | 10 | 50 | K1N10G5S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 6 | 1 | 51 | K1N1G6S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 6 | 2 | 52 | K1N2G6S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 6 | 3 | 53 | K1N3G6S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 6 | 4 | 54 | K1N4G6S1P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 6 | 5 | 55 | K1N5G6S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 6 | 6 | 56 | K1N6G6S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 6 | 7 | 57 | K1N7G6S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 6 | 8 | 58 | K1N8G6S1P2ED | 4 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 6 | 9 | 59 | K1N9G6S1P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 6 | 10 | 60 | K1N10G6S1P2ED | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 7 | 1 | 61 | K1N1G7S1P2ED | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 7 | 2 | 62 | K1N2G7S1P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 7 | 3 | 63 | K1N3G7S1P2ED | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 7 | 4 | 64 | K1N4G7S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 7 | 5 | 65 | K1N5G7S1P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 7 | 6 | 66 | K1N6G7S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 7 | 7 | 67 | K1N7G7S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 7 | 8 | 68 | K1N8G7S1P2ED | 7 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 7 | 9 | 69 | K1N9G7S1P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 7 | 10 | 70 | K1N10G7S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 8 | 1 | 71 | K1N1G8S1P2ED | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 8 | 2 | 72 | K1N2G8S1P2ED | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 8 | 3 | 73 | K1N3G8S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 8 | 4 | 74 | K1N4G8S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 8 | 5 | 75 | K1N5G8S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 8 | 6 | 76 | K1N6G8S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 8 | 7 | 77 | K1N7G8S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 8 | 8 | 78 | K1N8G8S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 8 | 9 | 79 | K1N9G8S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 8 | 10 | 80 | K1N10G8S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 9 | 1 | 81 | K1N1G9S1P2ED | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 9 | 2 | 82 | K1N2G9S1P2ED | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 9 | 3 | 83 | K1N3G9S1P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 9 | 4 | 84 | K1N4G9S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 9 | 5 | 85 | K1N5G9S1P2ED | 10 | 1 | 1 | Bloqueada | 1 | 1 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 9 | 6 | 86 | K1N6G9S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 9 | 7 | 87 | K1N7G9S1P2ED | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 9 | 8 | 88 | K1N8G9S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 9 | 9 | 89 | K1N9G9S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 9 | 10 | 90 | K1N10G9S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 10 | 1 | 91 | K1N1G10S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 10 | 2 | 92 | K1N2G10S1P2ED | 5 | 0 | 0 | Observar | 1 | 1 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 10 | 3 | 93 | K1N3G10S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 10 | 4 | 94 | K1N4G10S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 10 | 5 | 95 | K1N5G10S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 10 | 6 | 96 | K1N6G10S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 10 | 7 | 97 | K1N7G10S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 10 | 8 | 98 | K1N8G10S1P2ED | 6 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 10 | 9 | 99 | K1N9G10S1P2ED | 7 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Cocina pequeña | S1ED | 10 | 10 | 100 | K1N10G10S1P2ED | 7 | 0 | 1 | Limpiar | 1 | 0 | 0 |

### Filas 401 a 500

| orden_en_curso | pasada | etapa | ambiente | ruta | fila | columna | grupo_P1 | neurona_P2 | votos | obstaculo | detectado | accion | sucia_antes | sucia_despues | fila_lista |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 1 | 1 | 1 | K1N1G1S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 1 | 2 | 2 | K1N2G1S2P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 1 | 3 | 3 | K1N3G1S2P2ED | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 1 | 4 | 4 | K1N4G1S2P2ED | 7 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 1 | 5 | 5 | K1N5G1S2P2ED | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 1 | 6 | 6 | K1N6G1S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 1 | 7 | 7 | K1N7G1S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 1 | 8 | 8 | K1N8G1S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 1 | 9 | 9 | K1N9G1S2P2ED | 7 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 1 | 10 | 10 | K1N10G1S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 2 | 1 | 11 | K1N1G2S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 2 | 2 | 12 | K1N2G2S2P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 2 | 3 | 13 | K1N3G2S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 2 | 4 | 14 | K1N4G2S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 2 | 5 | 15 | K1N5G2S2P2ED | 4 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 2 | 6 | 16 | K1N6G2S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 2 | 7 | 17 | K1N7G2S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 2 | 8 | 18 | K1N8G2S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 2 | 9 | 19 | K1N9G2S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 2 | 10 | 20 | K1N10G2S2P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 3 | 1 | 21 | K1N1G3S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 3 | 2 | 22 | K1N2G3S2P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 3 | 3 | 23 | K1N3G3S2P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 3 | 4 | 24 | K1N4G3S2P2ED | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 3 | 5 | 25 | K1N5G3S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 3 | 6 | 26 | K1N6G3S2P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 3 | 7 | 27 | K1N7G3S2P2ED | 7 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 3 | 8 | 28 | K1N8G3S2P2ED | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 3 | 9 | 29 | K1N9G3S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 3 | 10 | 30 | K1N10G3S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 4 | 1 | 31 | K1N1G4S2P2ED | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 4 | 2 | 32 | K1N2G4S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 4 | 3 | 33 | K1N3G4S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 4 | 4 | 34 | K1N4G4S2P2ED | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 4 | 5 | 35 | K1N5G4S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 4 | 6 | 36 | K1N6G4S2P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 4 | 7 | 37 | K1N7G4S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 4 | 8 | 38 | K1N8G4S2P2ED | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 4 | 9 | 39 | K1N9G4S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 4 | 10 | 40 | K1N10G4S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 5 | 1 | 41 | K1N1G5S2P2ED | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 5 | 2 | 42 | K1N2G5S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 5 | 3 | 43 | K1N3G5S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 5 | 4 | 44 | K1N4G5S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 5 | 5 | 45 | K1N5G5S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 5 | 6 | 46 | K1N6G5S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 5 | 7 | 47 | K1N7G5S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 5 | 8 | 48 | K1N8G5S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 5 | 9 | 49 | K1N9G5S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 5 | 10 | 50 | K1N10G5S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 6 | 1 | 51 | K1N1G6S2P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 6 | 2 | 52 | K1N2G6S2P2ED | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 6 | 3 | 53 | K1N3G6S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 6 | 4 | 54 | K1N4G6S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 6 | 5 | 55 | K1N5G6S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 6 | 6 | 56 | K1N6G6S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 6 | 7 | 57 | K1N7G6S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 6 | 8 | 58 | K1N8G6S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 6 | 9 | 59 | K1N9G6S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 6 | 10 | 60 | K1N10G6S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 7 | 1 | 61 | K1N1G7S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 7 | 2 | 62 | K1N2G7S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 7 | 3 | 63 | K1N3G7S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 7 | 4 | 64 | K1N4G7S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 7 | 5 | 65 | K1N5G7S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 7 | 6 | 66 | K1N6G7S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 7 | 7 | 67 | K1N7G7S2P2ED | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 7 | 8 | 68 | K1N8G7S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 7 | 9 | 69 | K1N9G7S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 7 | 10 | 70 | K1N10G7S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 8 | 1 | 71 | K1N1G8S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 8 | 2 | 72 | K1N2G8S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 8 | 3 | 73 | K1N3G8S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 8 | 4 | 74 | K1N4G8S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 8 | 5 | 75 | K1N5G8S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 8 | 6 | 76 | K1N6G8S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 8 | 7 | 77 | K1N7G8S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 8 | 8 | 78 | K1N8G8S2P2ED | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 8 | 9 | 79 | K1N9G8S2P2ED | 4 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 8 | 10 | 80 | K1N10G8S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 9 | 1 | 81 | K1N1G9S2P2ED | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 9 | 2 | 82 | K1N2G9S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 9 | 3 | 83 | K1N3G9S2P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 9 | 4 | 84 | K1N4G9S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 9 | 5 | 85 | K1N5G9S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 9 | 6 | 86 | K1N6G9S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 9 | 7 | 87 | K1N7G9S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 9 | 8 | 88 | K1N8G9S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 9 | 9 | 89 | K1N9G9S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 9 | 10 | 90 | K1N10G9S2P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 10 | 1 | 91 | K1N1G10S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 10 | 2 | 92 | K1N2G10S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 10 | 3 | 93 | K1N3G10S2P2ED | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 10 | 4 | 94 | K1N4G10S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 10 | 5 | 95 | K1N5G10S2P2ED | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 10 | 6 | 96 | K1N6G10S2P2ED | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 10 | 7 | 97 | K1N7G10S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 10 | 8 | 98 | K1N8G10S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 10 | 9 | 99 | K1N9G10S2P2ED | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 1 | S2ED | 10 | 10 | 100 | K1N10G10S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |

### Filas 501 a 600

| orden_en_curso | pasada | etapa | ambiente | ruta | fila | columna | grupo_P1 | neurona_P2 | votos | obstaculo | detectado | accion | sucia_antes | sucia_despues | fila_lista |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 1 | 1 | 1 | K1N1G1S3P2ED | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 1 | 2 | 2 | K1N2G1S3P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 1 | 3 | 3 | K1N3G1S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 1 | 4 | 4 | K1N4G1S3P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 1 | 5 | 5 | K1N5G1S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 1 | 6 | 6 | K1N6G1S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 1 | 7 | 7 | K1N7G1S3P2ED | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 1 | 8 | 8 | K1N8G1S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 1 | 9 | 9 | K1N9G1S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 1 | 10 | 10 | K1N10G1S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 2 | 1 | 11 | K1N1G2S3P2ED | 7 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 2 | 2 | 12 | K1N2G2S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 2 | 3 | 13 | K1N3G2S3P2ED | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 2 | 4 | 14 | K1N4G2S3P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 2 | 5 | 15 | K1N5G2S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 2 | 6 | 16 | K1N6G2S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 2 | 7 | 17 | K1N7G2S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 2 | 8 | 18 | K1N8G2S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 2 | 9 | 19 | K1N9G2S3P2ED | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 2 | 10 | 20 | K1N10G2S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 3 | 1 | 21 | K1N1G3S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 3 | 2 | 22 | K1N2G3S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 3 | 3 | 23 | K1N3G3S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 3 | 4 | 24 | K1N4G3S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 3 | 5 | 25 | K1N5G3S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 3 | 6 | 26 | K1N6G3S3P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 3 | 7 | 27 | K1N7G3S3P2ED | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 3 | 8 | 28 | K1N8G3S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 3 | 9 | 29 | K1N9G3S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 3 | 10 | 30 | K1N10G3S3P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 4 | 1 | 31 | K1N1G4S3P2ED | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 4 | 2 | 32 | K1N2G4S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 4 | 3 | 33 | K1N3G4S3P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 4 | 4 | 34 | K1N4G4S3P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 4 | 5 | 35 | K1N5G4S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 4 | 6 | 36 | K1N6G4S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 4 | 7 | 37 | K1N7G4S3P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 4 | 8 | 38 | K1N8G4S3P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 4 | 9 | 39 | K1N9G4S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 4 | 10 | 40 | K1N10G4S3P2ED | 4 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 5 | 1 | 41 | K1N1G5S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 5 | 2 | 42 | K1N2G5S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 5 | 3 | 43 | K1N3G5S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 5 | 4 | 44 | K1N4G5S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 5 | 5 | 45 | K1N5G5S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 5 | 6 | 46 | K1N6G5S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 5 | 7 | 47 | K1N7G5S3P2ED | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 5 | 8 | 48 | K1N8G5S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 5 | 9 | 49 | K1N9G5S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 5 | 10 | 50 | K1N10G5S3P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 6 | 1 | 51 | K1N1G6S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 6 | 2 | 52 | K1N2G6S3P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 6 | 3 | 53 | K1N3G6S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 6 | 4 | 54 | K1N4G6S3P2ED | 7 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 6 | 5 | 55 | K1N5G6S3P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 6 | 6 | 56 | K1N6G6S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 6 | 7 | 57 | K1N7G6S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 6 | 8 | 58 | K1N8G6S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 6 | 9 | 59 | K1N9G6S3P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 6 | 10 | 60 | K1N10G6S3P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 7 | 1 | 61 | K1N1G7S3P2ED | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 7 | 2 | 62 | K1N2G7S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 7 | 3 | 63 | K1N3G7S3P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 7 | 4 | 64 | K1N4G7S3P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 7 | 5 | 65 | K1N5G7S3P2ED | 4 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 7 | 6 | 66 | K1N6G7S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 7 | 7 | 67 | K1N7G7S3P2ED | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 7 | 8 | 68 | K1N8G7S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 7 | 9 | 69 | K1N9G7S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 7 | 10 | 70 | K1N10G7S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 8 | 1 | 71 | K1N1G8S3P2ED | 7 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 8 | 2 | 72 | K1N2G8S3P2ED | 6 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 8 | 3 | 73 | K1N3G8S3P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 8 | 4 | 74 | K1N4G8S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 8 | 5 | 75 | K1N5G8S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 8 | 6 | 76 | K1N6G8S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 8 | 7 | 77 | K1N7G8S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 8 | 8 | 78 | K1N8G8S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 8 | 9 | 79 | K1N9G8S3P2ED | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 8 | 10 | 80 | K1N10G8S3P2ED | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 9 | 1 | 81 | K1N1G9S3P2ED | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 9 | 2 | 82 | K1N2G9S3P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 9 | 3 | 83 | K1N3G9S3P2ED | 6 | 0 | 1 | Limpiar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 9 | 4 | 84 | K1N4G9S3P2ED | 7 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 9 | 5 | 85 | K1N5G9S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 9 | 6 | 86 | K1N6G9S3P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 9 | 7 | 87 | K1N7G9S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 9 | 8 | 88 | K1N8G9S3P2ED | 4 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 9 | 9 | 89 | K1N9G9S3P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 9 | 10 | 90 | K1N10G9S3P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 10 | 1 | 91 | K1N1G10S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 10 | 2 | 92 | K1N2G10S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 10 | 3 | 93 | K1N3G10S3P2ED | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 10 | 4 | 94 | K1N4G10S3P2ED | 10 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 10 | 5 | 95 | K1N5G10S3P2ED | 7 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 10 | 6 | 96 | K1N6G10S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 10 | 7 | 97 | K1N7G10S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 10 | 8 | 98 | K1N8G10S3P2ED | 4 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 10 | 9 | 99 | K1N9G10S3P2ED | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 1 | Inspeccionar y limpiar | Baño 2 | S3ED | 10 | 10 | 100 | K1N10G10S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |

### Filas 601 a 700

| orden_en_curso | pasada | etapa | ambiente | ruta | fila | columna | grupo_P1 | neurona_P2 | votos | obstaculo | detectado | accion | sucia_antes | sucia_despues | fila_lista |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 1 | 1 | 1 | K1N1G1S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 1 | 2 | 2 | K1N2G1S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 1 | 3 | 3 | K1N3G1S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 1 | 4 | 4 | K1N4G1S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 1 | 5 | 5 | K1N5G1S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 1 | 6 | 6 | K1N6G1S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 1 | 7 | 7 | K1N7G1S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 1 | 8 | 8 | K1N8G1S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 1 | 9 | 9 | K1N9G1S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 1 | 10 | 10 | K1N10G1S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 2 | 1 | 11 | K1N1G2S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 2 | 2 | 12 | K1N2G2S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 2 | 3 | 13 | K1N3G2S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 2 | 4 | 14 | K1N4G2S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 2 | 5 | 15 | K1N5G2S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 2 | 6 | 16 | K1N6G2S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 2 | 7 | 17 | K1N7G2S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 2 | 8 | 18 | K1N8G2S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 2 | 9 | 19 | K1N9G2S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 2 | 10 | 20 | K1N10G2S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 3 | 1 | 21 | K1N1G3S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 3 | 2 | 22 | K1N2G3S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 3 | 3 | 23 | K1N3G3S1P2EI | 7 | 1 | 1 | Bloqueada | 1 | 1 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 3 | 4 | 24 | K1N4G3S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 3 | 5 | 25 | K1N5G3S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 3 | 6 | 26 | K1N6G3S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 3 | 7 | 27 | K1N7G3S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 3 | 8 | 28 | K1N8G3S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 3 | 9 | 29 | K1N9G3S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 3 | 10 | 30 | K1N10G3S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 4 | 1 | 31 | K1N1G4S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 4 | 2 | 32 | K1N2G4S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 4 | 3 | 33 | K1N3G4S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 4 | 4 | 34 | K1N4G4S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 4 | 5 | 35 | K1N5G4S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 4 | 6 | 36 | K1N6G4S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 4 | 7 | 37 | K1N7G4S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 4 | 8 | 38 | K1N8G4S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 4 | 9 | 39 | K1N9G4S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 4 | 10 | 40 | K1N10G4S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 5 | 1 | 41 | K1N1G5S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 5 | 2 | 42 | K1N2G5S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 5 | 3 | 43 | K1N3G5S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 5 | 4 | 44 | K1N4G5S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 5 | 5 | 45 | K1N5G5S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 5 | 6 | 46 | K1N6G5S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 5 | 7 | 47 | K1N7G5S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 5 | 8 | 48 | K1N8G5S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 5 | 9 | 49 | K1N9G5S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 5 | 10 | 50 | K1N10G5S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 6 | 1 | 51 | K1N1G6S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 6 | 2 | 52 | K1N2G6S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 6 | 3 | 53 | K1N3G6S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 6 | 4 | 54 | K1N4G6S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 6 | 5 | 55 | K1N5G6S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 6 | 6 | 56 | K1N6G6S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 6 | 7 | 57 | K1N7G6S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 6 | 8 | 58 | K1N8G6S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 6 | 9 | 59 | K1N9G6S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 6 | 10 | 60 | K1N10G6S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 7 | 1 | 61 | K1N1G7S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 7 | 2 | 62 | K1N2G7S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 7 | 3 | 63 | K1N3G7S1P2EI | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 7 | 4 | 64 | K1N4G7S1P2EI | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 7 | 5 | 65 | K1N5G7S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 7 | 6 | 66 | K1N6G7S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 7 | 7 | 67 | K1N7G7S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 7 | 8 | 68 | K1N8G7S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 7 | 9 | 69 | K1N9G7S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 7 | 10 | 70 | K1N10G7S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 8 | 1 | 71 | K1N1G8S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 8 | 2 | 72 | K1N2G8S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 8 | 3 | 73 | K1N3G8S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 8 | 4 | 74 | K1N4G8S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 8 | 5 | 75 | K1N5G8S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 8 | 6 | 76 | K1N6G8S1P2EI | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 8 | 7 | 77 | K1N7G8S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 8 | 8 | 78 | K1N8G8S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 8 | 9 | 79 | K1N9G8S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 8 | 10 | 80 | K1N10G8S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 9 | 1 | 81 | K1N1G9S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 9 | 2 | 82 | K1N2G9S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 9 | 3 | 83 | K1N3G9S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 9 | 4 | 84 | K1N4G9S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 9 | 5 | 85 | K1N5G9S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 9 | 6 | 86 | K1N6G9S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 9 | 7 | 87 | K1N7G9S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 9 | 8 | 88 | K1N8G9S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 9 | 9 | 89 | K1N9G9S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 9 | 10 | 90 | K1N10G9S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 10 | 1 | 91 | K1N1G10S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 10 | 2 | 92 | K1N2G10S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 10 | 3 | 93 | K1N3G10S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 10 | 4 | 94 | K1N4G10S1P2EI | 5 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 10 | 5 | 95 | K1N5G10S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 10 | 6 | 96 | K1N6G10S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 10 | 7 | 97 | K1N7G10S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 10 | 8 | 98 | K1N8G10S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 10 | 9 | 99 | K1N9G10S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 1 | S1EI | 10 | 10 | 100 | K1N10G10S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |

### Filas 701 a 800

| orden_en_curso | pasada | etapa | ambiente | ruta | fila | columna | grupo_P1 | neurona_P2 | votos | obstaculo | detectado | accion | sucia_antes | sucia_despues | fila_lista |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 1 | 1 | 1 | K1N1G1S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 1 | 2 | 2 | K1N2G1S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 1 | 3 | 3 | K1N3G1S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 1 | 4 | 4 | K1N4G1S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 1 | 5 | 5 | K1N5G1S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 1 | 6 | 6 | K1N6G1S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 1 | 7 | 7 | K1N7G1S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 1 | 8 | 8 | K1N8G1S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 1 | 9 | 9 | K1N9G1S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 1 | 10 | 10 | K1N10G1S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 2 | 1 | 11 | K1N1G2S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 2 | 2 | 12 | K1N2G2S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 2 | 3 | 13 | K1N3G2S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 2 | 4 | 14 | K1N4G2S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 2 | 5 | 15 | K1N5G2S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 2 | 6 | 16 | K1N6G2S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 2 | 7 | 17 | K1N7G2S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 2 | 8 | 18 | K1N8G2S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 2 | 9 | 19 | K1N9G2S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 2 | 10 | 20 | K1N10G2S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 3 | 1 | 21 | K1N1G3S2P2EI | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 3 | 2 | 22 | K1N2G3S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 3 | 3 | 23 | K1N3G3S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 3 | 4 | 24 | K1N4G3S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 3 | 5 | 25 | K1N5G3S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 3 | 6 | 26 | K1N6G3S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 3 | 7 | 27 | K1N7G3S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 3 | 8 | 28 | K1N8G3S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 3 | 9 | 29 | K1N9G3S2P2EI | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 3 | 10 | 30 | K1N10G3S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 4 | 1 | 31 | K1N1G4S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 4 | 2 | 32 | K1N2G4S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 4 | 3 | 33 | K1N3G4S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 4 | 4 | 34 | K1N4G4S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 4 | 5 | 35 | K1N5G4S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 4 | 6 | 36 | K1N6G4S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 4 | 7 | 37 | K1N7G4S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 4 | 8 | 38 | K1N8G4S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 4 | 9 | 39 | K1N9G4S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 4 | 10 | 40 | K1N10G4S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 5 | 1 | 41 | K1N1G5S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 5 | 2 | 42 | K1N2G5S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 5 | 3 | 43 | K1N3G5S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 5 | 4 | 44 | K1N4G5S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 5 | 5 | 45 | K1N5G5S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 5 | 6 | 46 | K1N6G5S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 5 | 7 | 47 | K1N7G5S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 5 | 8 | 48 | K1N8G5S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 5 | 9 | 49 | K1N9G5S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 5 | 10 | 50 | K1N10G5S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 6 | 1 | 51 | K1N1G6S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 6 | 2 | 52 | K1N2G6S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 6 | 3 | 53 | K1N3G6S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 6 | 4 | 54 | K1N4G6S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 6 | 5 | 55 | K1N5G6S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 6 | 6 | 56 | K1N6G6S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 6 | 7 | 57 | K1N7G6S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 6 | 8 | 58 | K1N8G6S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 6 | 9 | 59 | K1N9G6S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 6 | 10 | 60 | K1N10G6S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 7 | 1 | 61 | K1N1G7S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 7 | 2 | 62 | K1N2G7S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 7 | 3 | 63 | K1N3G7S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 7 | 4 | 64 | K1N4G7S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 7 | 5 | 65 | K1N5G7S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 7 | 6 | 66 | K1N6G7S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 7 | 7 | 67 | K1N7G7S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 7 | 8 | 68 | K1N8G7S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 7 | 9 | 69 | K1N9G7S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 7 | 10 | 70 | K1N10G7S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 8 | 1 | 71 | K1N1G8S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 8 | 2 | 72 | K1N2G8S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 8 | 3 | 73 | K1N3G8S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 8 | 4 | 74 | K1N4G8S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 8 | 5 | 75 | K1N5G8S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 8 | 6 | 76 | K1N6G8S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 8 | 7 | 77 | K1N7G8S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 8 | 8 | 78 | K1N8G8S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 8 | 9 | 79 | K1N9G8S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 8 | 10 | 80 | K1N10G8S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 9 | 1 | 81 | K1N1G9S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 9 | 2 | 82 | K1N2G9S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 9 | 3 | 83 | K1N3G9S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 9 | 4 | 84 | K1N4G9S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 9 | 5 | 85 | K1N5G9S2P2EI | 5 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 9 | 6 | 86 | K1N6G9S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 9 | 7 | 87 | K1N7G9S2P2EI | 8 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 9 | 8 | 88 | K1N8G9S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 9 | 9 | 89 | K1N9G9S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 9 | 10 | 90 | K1N10G9S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 10 | 1 | 91 | K1N1G10S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 10 | 2 | 92 | K1N2G10S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 10 | 3 | 93 | K1N3G10S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 10 | 4 | 94 | K1N4G10S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 10 | 5 | 95 | K1N5G10S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 10 | 6 | 96 | K1N6G10S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 10 | 7 | 97 | K1N7G10S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 10 | 8 | 98 | K1N8G10S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 10 | 9 | 99 | K1N9G10S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Dormitorio 2 | S2EI | 10 | 10 | 100 | K1N10G10S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |

### Filas 801 a 900

| orden_en_curso | pasada | etapa | ambiente | ruta | fila | columna | grupo_P1 | neurona_P2 | votos | obstaculo | detectado | accion | sucia_antes | sucia_despues | fila_lista |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 1 | 1 | 1 | K1N1G1S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 1 | 2 | 2 | K1N2G1S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 1 | 3 | 3 | K1N3G1S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 1 | 4 | 4 | K1N4G1S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 1 | 5 | 5 | K1N5G1S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 1 | 6 | 6 | K1N6G1S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 1 | 7 | 7 | K1N7G1S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 1 | 8 | 8 | K1N8G1S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 1 | 9 | 9 | K1N9G1S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 1 | 10 | 10 | K1N10G1S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 2 | 1 | 11 | K1N1G2S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 2 | 2 | 12 | K1N2G2S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 2 | 3 | 13 | K1N3G2S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 2 | 4 | 14 | K1N4G2S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 2 | 5 | 15 | K1N5G2S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 2 | 6 | 16 | K1N6G2S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 2 | 7 | 17 | K1N7G2S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 2 | 8 | 18 | K1N8G2S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 2 | 9 | 19 | K1N9G2S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 2 | 10 | 20 | K1N10G2S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 3 | 1 | 21 | K1N1G3S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 3 | 2 | 22 | K1N2G3S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 3 | 3 | 23 | K1N3G3S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 3 | 4 | 24 | K1N4G3S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 3 | 5 | 25 | K1N5G3S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 3 | 6 | 26 | K1N6G3S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 3 | 7 | 27 | K1N7G3S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 3 | 8 | 28 | K1N8G3S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 3 | 9 | 29 | K1N9G3S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 3 | 10 | 30 | K1N10G3S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 4 | 1 | 31 | K1N1G4S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 4 | 2 | 32 | K1N2G4S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 4 | 3 | 33 | K1N3G4S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 4 | 4 | 34 | K1N4G4S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 4 | 5 | 35 | K1N5G4S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 4 | 6 | 36 | K1N6G4S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 4 | 7 | 37 | K1N7G4S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 4 | 8 | 38 | K1N8G4S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 4 | 9 | 39 | K1N9G4S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 4 | 10 | 40 | K1N10G4S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 5 | 1 | 41 | K1N1G5S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 5 | 2 | 42 | K1N2G5S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 5 | 3 | 43 | K1N3G5S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 5 | 4 | 44 | K1N4G5S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 5 | 5 | 45 | K1N5G5S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 5 | 6 | 46 | K1N6G5S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 5 | 7 | 47 | K1N7G5S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 5 | 8 | 48 | K1N8G5S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 5 | 9 | 49 | K1N9G5S3P2EI | 7 | 1 | 1 | Bloqueada | 1 | 1 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 5 | 10 | 50 | K1N10G5S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 6 | 1 | 51 | K1N1G6S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 6 | 2 | 52 | K1N2G6S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 6 | 3 | 53 | K1N3G6S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 6 | 4 | 54 | K1N4G6S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 6 | 5 | 55 | K1N5G6S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 6 | 6 | 56 | K1N6G6S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 6 | 7 | 57 | K1N7G6S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 6 | 8 | 58 | K1N8G6S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 6 | 9 | 59 | K1N9G6S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 6 | 10 | 60 | K1N10G6S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 7 | 1 | 61 | K1N1G7S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 7 | 2 | 62 | K1N2G7S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 7 | 3 | 63 | K1N3G7S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 7 | 4 | 64 | K1N4G7S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 7 | 5 | 65 | K1N5G7S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 7 | 6 | 66 | K1N6G7S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 7 | 7 | 67 | K1N7G7S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 7 | 8 | 68 | K1N8G7S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 7 | 9 | 69 | K1N9G7S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 7 | 10 | 70 | K1N10G7S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 8 | 1 | 71 | K1N1G8S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 8 | 2 | 72 | K1N2G8S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 8 | 3 | 73 | K1N3G8S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 8 | 4 | 74 | K1N4G8S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 8 | 5 | 75 | K1N5G8S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 8 | 6 | 76 | K1N6G8S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 8 | 7 | 77 | K1N7G8S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 8 | 8 | 78 | K1N8G8S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 8 | 9 | 79 | K1N9G8S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 8 | 10 | 80 | K1N10G8S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 9 | 1 | 81 | K1N1G9S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 9 | 2 | 82 | K1N2G9S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 9 | 3 | 83 | K1N3G9S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 9 | 4 | 84 | K1N4G9S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 9 | 5 | 85 | K1N5G9S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 9 | 6 | 86 | K1N6G9S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 9 | 7 | 87 | K1N7G9S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 9 | 8 | 88 | K1N8G9S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 9 | 9 | 89 | K1N9G9S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 9 | 10 | 90 | K1N10G9S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 10 | 1 | 91 | K1N1G10S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 10 | 2 | 92 | K1N2G10S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 10 | 3 | 93 | K1N3G10S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 10 | 4 | 94 | K1N4G10S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 10 | 5 | 95 | K1N5G10S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 10 | 6 | 96 | K1N6G10S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 10 | 7 | 97 | K1N7G10S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 10 | 8 | 98 | K1N8G10S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 10 | 9 | 99 | K1N9G10S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Sala | S3EI | 10 | 10 | 100 | K1N10G10S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |

### Filas 901 a 1000

| orden_en_curso | pasada | etapa | ambiente | ruta | fila | columna | grupo_P1 | neurona_P2 | votos | obstaculo | detectado | accion | sucia_antes | sucia_despues | fila_lista |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 1 | 1 | 1 | K1N1G1S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 1 | 2 | 2 | K1N2G1S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 1 | 3 | 3 | K1N3G1S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 1 | 4 | 4 | K1N4G1S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 1 | 5 | 5 | K1N5G1S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 1 | 6 | 6 | K1N6G1S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 1 | 7 | 7 | K1N7G1S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 1 | 8 | 8 | K1N8G1S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 1 | 9 | 9 | K1N9G1S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 1 | 10 | 10 | K1N10G1S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 2 | 1 | 11 | K1N1G2S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 2 | 2 | 12 | K1N2G2S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 2 | 3 | 13 | K1N3G2S1P2ED | 5 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 2 | 4 | 14 | K1N4G2S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 2 | 5 | 15 | K1N5G2S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 2 | 6 | 16 | K1N6G2S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 2 | 7 | 17 | K1N7G2S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 2 | 8 | 18 | K1N8G2S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 2 | 9 | 19 | K1N9G2S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 2 | 10 | 20 | K1N10G2S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 3 | 1 | 21 | K1N1G3S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 3 | 2 | 22 | K1N2G3S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 3 | 3 | 23 | K1N3G3S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 3 | 4 | 24 | K1N4G3S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 3 | 5 | 25 | K1N5G3S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 3 | 6 | 26 | K1N6G3S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 3 | 7 | 27 | K1N7G3S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 3 | 8 | 28 | K1N8G3S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 3 | 9 | 29 | K1N9G3S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 3 | 10 | 30 | K1N10G3S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 4 | 1 | 31 | K1N1G4S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 4 | 2 | 32 | K1N2G4S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 4 | 3 | 33 | K1N3G4S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 4 | 4 | 34 | K1N4G4S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 4 | 5 | 35 | K1N5G4S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 4 | 6 | 36 | K1N6G4S1P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 4 | 7 | 37 | K1N7G4S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 4 | 8 | 38 | K1N8G4S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 4 | 9 | 39 | K1N9G4S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 4 | 10 | 40 | K1N10G4S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 5 | 1 | 41 | K1N1G5S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 5 | 2 | 42 | K1N2G5S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 5 | 3 | 43 | K1N3G5S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 5 | 4 | 44 | K1N4G5S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 5 | 5 | 45 | K1N5G5S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 5 | 6 | 46 | K1N6G5S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 5 | 7 | 47 | K1N7G5S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 5 | 8 | 48 | K1N8G5S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 5 | 9 | 49 | K1N9G5S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 5 | 10 | 50 | K1N10G5S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 6 | 1 | 51 | K1N1G6S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 6 | 2 | 52 | K1N2G6S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 6 | 3 | 53 | K1N3G6S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 6 | 4 | 54 | K1N4G6S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 6 | 5 | 55 | K1N5G6S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 6 | 6 | 56 | K1N6G6S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 6 | 7 | 57 | K1N7G6S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 6 | 8 | 58 | K1N8G6S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 6 | 9 | 59 | K1N9G6S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 6 | 10 | 60 | K1N10G6S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 7 | 1 | 61 | K1N1G7S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 7 | 2 | 62 | K1N2G7S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 7 | 3 | 63 | K1N3G7S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 7 | 4 | 64 | K1N4G7S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 7 | 5 | 65 | K1N5G7S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 7 | 6 | 66 | K1N6G7S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 7 | 7 | 67 | K1N7G7S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 7 | 8 | 68 | K1N8G7S1P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 7 | 9 | 69 | K1N9G7S1P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 7 | 10 | 70 | K1N10G7S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 8 | 1 | 71 | K1N1G8S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 8 | 2 | 72 | K1N2G8S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 8 | 3 | 73 | K1N3G8S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 8 | 4 | 74 | K1N4G8S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 8 | 5 | 75 | K1N5G8S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 8 | 6 | 76 | K1N6G8S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 8 | 7 | 77 | K1N7G8S1P2ED | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 8 | 8 | 78 | K1N8G8S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 8 | 9 | 79 | K1N9G8S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 8 | 10 | 80 | K1N10G8S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 9 | 1 | 81 | K1N1G9S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 9 | 2 | 82 | K1N2G9S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 9 | 3 | 83 | K1N3G9S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 9 | 4 | 84 | K1N4G9S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 9 | 5 | 85 | K1N5G9S1P2ED | 7 | 1 | 1 | Bloqueada | 1 | 1 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 9 | 6 | 86 | K1N6G9S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 9 | 7 | 87 | K1N7G9S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 9 | 8 | 88 | K1N8G9S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 9 | 9 | 89 | K1N9G9S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 9 | 10 | 90 | K1N10G9S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 10 | 1 | 91 | K1N1G10S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 10 | 2 | 92 | K1N2G10S1P2ED | 9 | 0 | 1 | Limpiar | 1 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 10 | 3 | 93 | K1N3G10S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 10 | 4 | 94 | K1N4G10S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 10 | 5 | 95 | K1N5G10S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 10 | 6 | 96 | K1N6G10S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 10 | 7 | 97 | K1N7G10S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 10 | 8 | 98 | K1N8G10S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 10 | 9 | 99 | K1N9G10S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Cocina pequeña | S1ED | 10 | 10 | 100 | K1N10G10S1P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |

### Filas 1001 a 1100

| orden_en_curso | pasada | etapa | ambiente | ruta | fila | columna | grupo_P1 | neurona_P2 | votos | obstaculo | detectado | accion | sucia_antes | sucia_despues | fila_lista |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 1 | 1 | 1 | K1N1G1S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 1 | 2 | 2 | K1N2G1S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 1 | 3 | 3 | K1N3G1S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 1 | 4 | 4 | K1N4G1S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 1 | 5 | 5 | K1N5G1S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 1 | 6 | 6 | K1N6G1S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 1 | 7 | 7 | K1N7G1S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 1 | 8 | 8 | K1N8G1S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 1 | 9 | 9 | K1N9G1S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 1 | 10 | 10 | K1N10G1S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 2 | 1 | 11 | K1N1G2S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 2 | 2 | 12 | K1N2G2S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 2 | 3 | 13 | K1N3G2S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 2 | 4 | 14 | K1N4G2S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 2 | 5 | 15 | K1N5G2S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 2 | 6 | 16 | K1N6G2S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 2 | 7 | 17 | K1N7G2S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 2 | 8 | 18 | K1N8G2S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 2 | 9 | 19 | K1N9G2S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 2 | 10 | 20 | K1N10G2S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 3 | 1 | 21 | K1N1G3S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 3 | 2 | 22 | K1N2G3S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 3 | 3 | 23 | K1N3G3S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 3 | 4 | 24 | K1N4G3S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 3 | 5 | 25 | K1N5G3S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 3 | 6 | 26 | K1N6G3S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 3 | 7 | 27 | K1N7G3S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 3 | 8 | 28 | K1N8G3S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 3 | 9 | 29 | K1N9G3S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 3 | 10 | 30 | K1N10G3S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 4 | 1 | 31 | K1N1G4S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 4 | 2 | 32 | K1N2G4S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 4 | 3 | 33 | K1N3G4S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 4 | 4 | 34 | K1N4G4S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 4 | 5 | 35 | K1N5G4S2P2ED | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 4 | 6 | 36 | K1N6G4S2P2ED | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 4 | 7 | 37 | K1N7G4S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 4 | 8 | 38 | K1N8G4S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 4 | 9 | 39 | K1N9G4S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 4 | 10 | 40 | K1N10G4S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 5 | 1 | 41 | K1N1G5S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 5 | 2 | 42 | K1N2G5S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 5 | 3 | 43 | K1N3G5S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 5 | 4 | 44 | K1N4G5S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 5 | 5 | 45 | K1N5G5S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 5 | 6 | 46 | K1N6G5S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 5 | 7 | 47 | K1N7G5S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 5 | 8 | 48 | K1N8G5S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 5 | 9 | 49 | K1N9G5S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 5 | 10 | 50 | K1N10G5S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 6 | 1 | 51 | K1N1G6S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 6 | 2 | 52 | K1N2G6S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 6 | 3 | 53 | K1N3G6S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 6 | 4 | 54 | K1N4G6S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 6 | 5 | 55 | K1N5G6S2P2ED | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 6 | 6 | 56 | K1N6G6S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 6 | 7 | 57 | K1N7G6S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 6 | 8 | 58 | K1N8G6S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 6 | 9 | 59 | K1N9G6S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 6 | 10 | 60 | K1N10G6S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 7 | 1 | 61 | K1N1G7S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 7 | 2 | 62 | K1N2G7S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 7 | 3 | 63 | K1N3G7S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 7 | 4 | 64 | K1N4G7S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 7 | 5 | 65 | K1N5G7S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 7 | 6 | 66 | K1N6G7S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 7 | 7 | 67 | K1N7G7S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 7 | 8 | 68 | K1N8G7S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 7 | 9 | 69 | K1N9G7S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 7 | 10 | 70 | K1N10G7S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 8 | 1 | 71 | K1N1G8S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 8 | 2 | 72 | K1N2G8S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 8 | 3 | 73 | K1N3G8S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 8 | 4 | 74 | K1N4G8S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 8 | 5 | 75 | K1N5G8S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 8 | 6 | 76 | K1N6G8S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 8 | 7 | 77 | K1N7G8S2P2ED | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 8 | 8 | 78 | K1N8G8S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 8 | 9 | 79 | K1N9G8S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 8 | 10 | 80 | K1N10G8S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 9 | 1 | 81 | K1N1G9S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 9 | 2 | 82 | K1N2G9S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 9 | 3 | 83 | K1N3G9S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 9 | 4 | 84 | K1N4G9S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 9 | 5 | 85 | K1N5G9S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 9 | 6 | 86 | K1N6G9S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 9 | 7 | 87 | K1N7G9S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 9 | 8 | 88 | K1N8G9S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 9 | 9 | 89 | K1N9G9S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 9 | 10 | 90 | K1N10G9S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 10 | 1 | 91 | K1N1G10S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 10 | 2 | 92 | K1N2G10S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 10 | 3 | 93 | K1N3G10S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 10 | 4 | 94 | K1N4G10S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 10 | 5 | 95 | K1N5G10S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 10 | 6 | 96 | K1N6G10S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 10 | 7 | 97 | K1N7G10S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 10 | 8 | 98 | K1N8G10S2P2ED | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 10 | 9 | 99 | K1N9G10S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 1 | S2ED | 10 | 10 | 100 | K1N10G10S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |

### Filas 1101 a 1200

| orden_en_curso | pasada | etapa | ambiente | ruta | fila | columna | grupo_P1 | neurona_P2 | votos | obstaculo | detectado | accion | sucia_antes | sucia_despues | fila_lista |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 1 | 1 | 1 | K1N1G1S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 1 | 2 | 2 | K1N2G1S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 1 | 3 | 3 | K1N3G1S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 1 | 4 | 4 | K1N4G1S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 1 | 5 | 5 | K1N5G1S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 1 | 6 | 6 | K1N6G1S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 1 | 7 | 7 | K1N7G1S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 1 | 8 | 8 | K1N8G1S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 1 | 9 | 9 | K1N9G1S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 1 | 10 | 10 | K1N10G1S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 2 | 1 | 11 | K1N1G2S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 2 | 2 | 12 | K1N2G2S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 2 | 3 | 13 | K1N3G2S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 2 | 4 | 14 | K1N4G2S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 2 | 5 | 15 | K1N5G2S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 2 | 6 | 16 | K1N6G2S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 2 | 7 | 17 | K1N7G2S3P2ED | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 2 | 8 | 18 | K1N8G2S3P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 2 | 9 | 19 | K1N9G2S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 2 | 10 | 20 | K1N10G2S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 3 | 1 | 21 | K1N1G3S3P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 3 | 2 | 22 | K1N2G3S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 3 | 3 | 23 | K1N3G3S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 3 | 4 | 24 | K1N4G3S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 3 | 5 | 25 | K1N5G3S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 3 | 6 | 26 | K1N6G3S3P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 3 | 7 | 27 | K1N7G3S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 3 | 8 | 28 | K1N8G3S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 3 | 9 | 29 | K1N9G3S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 3 | 10 | 30 | K1N10G3S3P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 4 | 1 | 31 | K1N1G4S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 4 | 2 | 32 | K1N2G4S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 4 | 3 | 33 | K1N3G4S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 4 | 4 | 34 | K1N4G4S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 4 | 5 | 35 | K1N5G4S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 4 | 6 | 36 | K1N6G4S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 4 | 7 | 37 | K1N7G4S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 4 | 8 | 38 | K1N8G4S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 4 | 9 | 39 | K1N9G4S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 4 | 10 | 40 | K1N10G4S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 5 | 1 | 41 | K1N1G5S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 5 | 2 | 42 | K1N2G5S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 5 | 3 | 43 | K1N3G5S3P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 5 | 4 | 44 | K1N4G5S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 5 | 5 | 45 | K1N5G5S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 5 | 6 | 46 | K1N6G5S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 5 | 7 | 47 | K1N7G5S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 5 | 8 | 48 | K1N8G5S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 5 | 9 | 49 | K1N9G5S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 5 | 10 | 50 | K1N10G5S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 6 | 1 | 51 | K1N1G6S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 6 | 2 | 52 | K1N2G6S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 6 | 3 | 53 | K1N3G6S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 6 | 4 | 54 | K1N4G6S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 6 | 5 | 55 | K1N5G6S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 6 | 6 | 56 | K1N6G6S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 6 | 7 | 57 | K1N7G6S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 6 | 8 | 58 | K1N8G6S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 6 | 9 | 59 | K1N9G6S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 6 | 10 | 60 | K1N10G6S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 7 | 1 | 61 | K1N1G7S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 7 | 2 | 62 | K1N2G7S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 7 | 3 | 63 | K1N3G7S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 7 | 4 | 64 | K1N4G7S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 7 | 5 | 65 | K1N5G7S3P2ED | 7 | 0 | 1 | Limpiar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 7 | 6 | 66 | K1N6G7S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 7 | 7 | 67 | K1N7G7S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 7 | 8 | 68 | K1N8G7S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 7 | 9 | 69 | K1N9G7S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 7 | 10 | 70 | K1N10G7S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 8 | 1 | 71 | K1N1G8S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 8 | 2 | 72 | K1N2G8S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 8 | 3 | 73 | K1N3G8S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 8 | 4 | 74 | K1N4G8S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 8 | 5 | 75 | K1N5G8S3P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 8 | 6 | 76 | K1N6G8S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 8 | 7 | 77 | K1N7G8S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 8 | 8 | 78 | K1N8G8S3P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 8 | 9 | 79 | K1N9G8S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 8 | 10 | 80 | K1N10G8S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 9 | 1 | 81 | K1N1G9S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 9 | 2 | 82 | K1N2G9S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 9 | 3 | 83 | K1N3G9S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 9 | 4 | 84 | K1N4G9S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 9 | 5 | 85 | K1N5G9S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 9 | 6 | 86 | K1N6G9S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 9 | 7 | 87 | K1N7G9S3P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 9 | 8 | 88 | K1N8G9S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 9 | 9 | 89 | K1N9G9S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 9 | 10 | 90 | K1N10G9S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 10 | 1 | 91 | K1N1G10S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 10 | 2 | 92 | K1N2G10S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 10 | 3 | 93 | K1N3G10S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 10 | 4 | 94 | K1N4G10S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 10 | 5 | 95 | K1N5G10S3P2ED | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 10 | 6 | 96 | K1N6G10S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 10 | 7 | 97 | K1N7G10S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 10 | 8 | 98 | K1N8G10S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 10 | 9 | 99 | K1N9G10S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 2 | Revisar y repasar | Baño 2 | S3ED | 10 | 10 | 100 | K1N10G10S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |

### Filas 1201 a 1300

| orden_en_curso | pasada | etapa | ambiente | ruta | fila | columna | grupo_P1 | neurona_P2 | votos | obstaculo | detectado | accion | sucia_antes | sucia_despues | fila_lista |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 1 | 1 | 1 | K1N1G1S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 1 | 2 | 2 | K1N2G1S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 1 | 3 | 3 | K1N3G1S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 1 | 4 | 4 | K1N4G1S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 1 | 5 | 5 | K1N5G1S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 1 | 6 | 6 | K1N6G1S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 1 | 7 | 7 | K1N7G1S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 1 | 8 | 8 | K1N8G1S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 1 | 9 | 9 | K1N9G1S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 1 | 10 | 10 | K1N10G1S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 2 | 1 | 11 | K1N1G2S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 2 | 2 | 12 | K1N2G2S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 2 | 3 | 13 | K1N3G2S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 2 | 4 | 14 | K1N4G2S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 2 | 5 | 15 | K1N5G2S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 2 | 6 | 16 | K1N6G2S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 2 | 7 | 17 | K1N7G2S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 2 | 8 | 18 | K1N8G2S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 2 | 9 | 19 | K1N9G2S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 2 | 10 | 20 | K1N10G2S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 3 | 1 | 21 | K1N1G3S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 3 | 2 | 22 | K1N2G3S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 3 | 3 | 23 | K1N3G3S1P2EI | 8 | 1 | 1 | Bloqueada | 1 | 1 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 3 | 4 | 24 | K1N4G3S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 3 | 5 | 25 | K1N5G3S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 3 | 6 | 26 | K1N6G3S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 3 | 7 | 27 | K1N7G3S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 3 | 8 | 28 | K1N8G3S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 3 | 9 | 29 | K1N9G3S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 3 | 10 | 30 | K1N10G3S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 4 | 1 | 31 | K1N1G4S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 4 | 2 | 32 | K1N2G4S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 4 | 3 | 33 | K1N3G4S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 4 | 4 | 34 | K1N4G4S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 4 | 5 | 35 | K1N5G4S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 4 | 6 | 36 | K1N6G4S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 4 | 7 | 37 | K1N7G4S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 4 | 8 | 38 | K1N8G4S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 4 | 9 | 39 | K1N9G4S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 4 | 10 | 40 | K1N10G4S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 5 | 1 | 41 | K1N1G5S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 5 | 2 | 42 | K1N2G5S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 5 | 3 | 43 | K1N3G5S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 5 | 4 | 44 | K1N4G5S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 5 | 5 | 45 | K1N5G5S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 5 | 6 | 46 | K1N6G5S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 5 | 7 | 47 | K1N7G5S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 5 | 8 | 48 | K1N8G5S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 5 | 9 | 49 | K1N9G5S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 5 | 10 | 50 | K1N10G5S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 6 | 1 | 51 | K1N1G6S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 6 | 2 | 52 | K1N2G6S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 6 | 3 | 53 | K1N3G6S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 6 | 4 | 54 | K1N4G6S1P2EI | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 6 | 5 | 55 | K1N5G6S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 6 | 6 | 56 | K1N6G6S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 6 | 7 | 57 | K1N7G6S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 6 | 8 | 58 | K1N8G6S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 6 | 9 | 59 | K1N9G6S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 6 | 10 | 60 | K1N10G6S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 7 | 1 | 61 | K1N1G7S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 7 | 2 | 62 | K1N2G7S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 7 | 3 | 63 | K1N3G7S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 7 | 4 | 64 | K1N4G7S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 7 | 5 | 65 | K1N5G7S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 7 | 6 | 66 | K1N6G7S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 7 | 7 | 67 | K1N7G7S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 7 | 8 | 68 | K1N8G7S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 7 | 9 | 69 | K1N9G7S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 7 | 10 | 70 | K1N10G7S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 8 | 1 | 71 | K1N1G8S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 8 | 2 | 72 | K1N2G8S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 8 | 3 | 73 | K1N3G8S1P2EI | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 8 | 4 | 74 | K1N4G8S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 8 | 5 | 75 | K1N5G8S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 8 | 6 | 76 | K1N6G8S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 8 | 7 | 77 | K1N7G8S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 8 | 8 | 78 | K1N8G8S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 8 | 9 | 79 | K1N9G8S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 8 | 10 | 80 | K1N10G8S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 9 | 1 | 81 | K1N1G9S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 9 | 2 | 82 | K1N2G9S1P2EI | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 9 | 3 | 83 | K1N3G9S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 9 | 4 | 84 | K1N4G9S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 9 | 5 | 85 | K1N5G9S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 9 | 6 | 86 | K1N6G9S1P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 9 | 7 | 87 | K1N7G9S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 9 | 8 | 88 | K1N8G9S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 9 | 9 | 89 | K1N9G9S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 9 | 10 | 90 | K1N10G9S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 10 | 1 | 91 | K1N1G10S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 10 | 2 | 92 | K1N2G10S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 10 | 3 | 93 | K1N3G10S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 10 | 4 | 94 | K1N4G10S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 10 | 5 | 95 | K1N5G10S1P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 10 | 6 | 96 | K1N6G10S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 10 | 7 | 97 | K1N7G10S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 10 | 8 | 98 | K1N8G10S1P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 10 | 9 | 99 | K1N9G10S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 1 | S1EI | 10 | 10 | 100 | K1N10G10S1P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |

### Filas 1301 a 1400

| orden_en_curso | pasada | etapa | ambiente | ruta | fila | columna | grupo_P1 | neurona_P2 | votos | obstaculo | detectado | accion | sucia_antes | sucia_despues | fila_lista |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 1 | 1 | 1 | K1N1G1S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 1 | 2 | 2 | K1N2G1S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 1 | 3 | 3 | K1N3G1S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 1 | 4 | 4 | K1N4G1S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 1 | 5 | 5 | K1N5G1S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 1 | 6 | 6 | K1N6G1S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 1 | 7 | 7 | K1N7G1S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 1 | 8 | 8 | K1N8G1S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 1 | 9 | 9 | K1N9G1S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 1 | 10 | 10 | K1N10G1S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 2 | 1 | 11 | K1N1G2S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 2 | 2 | 12 | K1N2G2S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 2 | 3 | 13 | K1N3G2S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 2 | 4 | 14 | K1N4G2S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 2 | 5 | 15 | K1N5G2S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 2 | 6 | 16 | K1N6G2S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 2 | 7 | 17 | K1N7G2S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 2 | 8 | 18 | K1N8G2S2P2EI | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 2 | 9 | 19 | K1N9G2S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 2 | 10 | 20 | K1N10G2S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 3 | 1 | 21 | K1N1G3S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 3 | 2 | 22 | K1N2G3S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 3 | 3 | 23 | K1N3G3S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 3 | 4 | 24 | K1N4G3S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 3 | 5 | 25 | K1N5G3S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 3 | 6 | 26 | K1N6G3S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 3 | 7 | 27 | K1N7G3S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 3 | 8 | 28 | K1N8G3S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 3 | 9 | 29 | K1N9G3S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 3 | 10 | 30 | K1N10G3S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 4 | 1 | 31 | K1N1G4S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 4 | 2 | 32 | K1N2G4S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 4 | 3 | 33 | K1N3G4S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 4 | 4 | 34 | K1N4G4S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 4 | 5 | 35 | K1N5G4S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 4 | 6 | 36 | K1N6G4S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 4 | 7 | 37 | K1N7G4S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 4 | 8 | 38 | K1N8G4S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 4 | 9 | 39 | K1N9G4S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 4 | 10 | 40 | K1N10G4S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 5 | 1 | 41 | K1N1G5S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 5 | 2 | 42 | K1N2G5S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 5 | 3 | 43 | K1N3G5S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 5 | 4 | 44 | K1N4G5S2P2EI | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 5 | 5 | 45 | K1N5G5S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 5 | 6 | 46 | K1N6G5S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 5 | 7 | 47 | K1N7G5S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 5 | 8 | 48 | K1N8G5S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 5 | 9 | 49 | K1N9G5S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 5 | 10 | 50 | K1N10G5S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 6 | 1 | 51 | K1N1G6S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 6 | 2 | 52 | K1N2G6S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 6 | 3 | 53 | K1N3G6S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 6 | 4 | 54 | K1N4G6S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 6 | 5 | 55 | K1N5G6S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 6 | 6 | 56 | K1N6G6S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 6 | 7 | 57 | K1N7G6S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 6 | 8 | 58 | K1N8G6S2P2EI | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 6 | 9 | 59 | K1N9G6S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 6 | 10 | 60 | K1N10G6S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 7 | 1 | 61 | K1N1G7S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 7 | 2 | 62 | K1N2G7S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 7 | 3 | 63 | K1N3G7S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 7 | 4 | 64 | K1N4G7S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 7 | 5 | 65 | K1N5G7S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 7 | 6 | 66 | K1N6G7S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 7 | 7 | 67 | K1N7G7S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 7 | 8 | 68 | K1N8G7S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 7 | 9 | 69 | K1N9G7S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 7 | 10 | 70 | K1N10G7S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 8 | 1 | 71 | K1N1G8S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 8 | 2 | 72 | K1N2G8S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 8 | 3 | 73 | K1N3G8S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 8 | 4 | 74 | K1N4G8S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 8 | 5 | 75 | K1N5G8S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 8 | 6 | 76 | K1N6G8S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 8 | 7 | 77 | K1N7G8S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 8 | 8 | 78 | K1N8G8S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 8 | 9 | 79 | K1N9G8S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 8 | 10 | 80 | K1N10G8S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 9 | 1 | 81 | K1N1G9S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 9 | 2 | 82 | K1N2G9S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 9 | 3 | 83 | K1N3G9S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 9 | 4 | 84 | K1N4G9S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 9 | 5 | 85 | K1N5G9S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 9 | 6 | 86 | K1N6G9S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 9 | 7 | 87 | K1N7G9S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 9 | 8 | 88 | K1N8G9S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 9 | 9 | 89 | K1N9G9S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 9 | 10 | 90 | K1N10G9S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 10 | 1 | 91 | K1N1G10S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 10 | 2 | 92 | K1N2G10S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 10 | 3 | 93 | K1N3G10S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 10 | 4 | 94 | K1N4G10S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 10 | 5 | 95 | K1N5G10S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 10 | 6 | 96 | K1N6G10S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 10 | 7 | 97 | K1N7G10S2P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 10 | 8 | 98 | K1N8G10S2P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 10 | 9 | 99 | K1N9G10S2P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Dormitorio 2 | S2EI | 10 | 10 | 100 | K1N10G10S2P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |

### Filas 1401 a 1500

| orden_en_curso | pasada | etapa | ambiente | ruta | fila | columna | grupo_P1 | neurona_P2 | votos | obstaculo | detectado | accion | sucia_antes | sucia_despues | fila_lista |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 1 | 1 | 1 | K1N1G1S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 1 | 2 | 2 | K1N2G1S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 1 | 3 | 3 | K1N3G1S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 1 | 4 | 4 | K1N4G1S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 1 | 5 | 5 | K1N5G1S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 1 | 6 | 6 | K1N6G1S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 1 | 7 | 7 | K1N7G1S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 1 | 8 | 8 | K1N8G1S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 1 | 9 | 9 | K1N9G1S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 1 | 10 | 10 | K1N10G1S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 2 | 1 | 11 | K1N1G2S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 2 | 2 | 12 | K1N2G2S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 2 | 3 | 13 | K1N3G2S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 2 | 4 | 14 | K1N4G2S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 2 | 5 | 15 | K1N5G2S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 2 | 6 | 16 | K1N6G2S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 2 | 7 | 17 | K1N7G2S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 2 | 8 | 18 | K1N8G2S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 2 | 9 | 19 | K1N9G2S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 2 | 10 | 20 | K1N10G2S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 3 | 1 | 21 | K1N1G3S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 3 | 2 | 22 | K1N2G3S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 3 | 3 | 23 | K1N3G3S3P2EI | 6 | 0 | 1 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 3 | 4 | 24 | K1N4G3S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 3 | 5 | 25 | K1N5G3S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 3 | 6 | 26 | K1N6G3S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 3 | 7 | 27 | K1N7G3S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 3 | 8 | 28 | K1N8G3S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 3 | 9 | 29 | K1N9G3S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 3 | 10 | 30 | K1N10G3S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 4 | 1 | 31 | K1N1G4S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 4 | 2 | 32 | K1N2G4S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 4 | 3 | 33 | K1N3G4S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 4 | 4 | 34 | K1N4G4S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 4 | 5 | 35 | K1N5G4S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 4 | 6 | 36 | K1N6G4S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 4 | 7 | 37 | K1N7G4S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 4 | 8 | 38 | K1N8G4S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 4 | 9 | 39 | K1N9G4S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 4 | 10 | 40 | K1N10G4S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 5 | 1 | 41 | K1N1G5S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 5 | 2 | 42 | K1N2G5S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 5 | 3 | 43 | K1N3G5S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 5 | 4 | 44 | K1N4G5S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 5 | 5 | 45 | K1N5G5S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 5 | 6 | 46 | K1N6G5S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 5 | 7 | 47 | K1N7G5S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 5 | 8 | 48 | K1N8G5S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 5 | 9 | 49 | K1N9G5S3P2EI | 8 | 1 | 1 | Bloqueada | 1 | 1 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 5 | 10 | 50 | K1N10G5S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 6 | 1 | 51 | K1N1G6S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 6 | 2 | 52 | K1N2G6S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 6 | 3 | 53 | K1N3G6S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 6 | 4 | 54 | K1N4G6S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 6 | 5 | 55 | K1N5G6S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 6 | 6 | 56 | K1N6G6S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 6 | 7 | 57 | K1N7G6S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 6 | 8 | 58 | K1N8G6S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 6 | 9 | 59 | K1N9G6S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 6 | 10 | 60 | K1N10G6S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 7 | 1 | 61 | K1N1G7S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 7 | 2 | 62 | K1N2G7S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 7 | 3 | 63 | K1N3G7S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 7 | 4 | 64 | K1N4G7S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 7 | 5 | 65 | K1N5G7S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 7 | 6 | 66 | K1N6G7S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 7 | 7 | 67 | K1N7G7S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 7 | 8 | 68 | K1N8G7S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 7 | 9 | 69 | K1N9G7S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 7 | 10 | 70 | K1N10G7S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 8 | 1 | 71 | K1N1G8S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 8 | 2 | 72 | K1N2G8S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 8 | 3 | 73 | K1N3G8S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 8 | 4 | 74 | K1N4G8S3P2EI | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 8 | 5 | 75 | K1N5G8S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 8 | 6 | 76 | K1N6G8S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 8 | 7 | 77 | K1N7G8S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 8 | 8 | 78 | K1N8G8S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 8 | 9 | 79 | K1N9G8S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 8 | 10 | 80 | K1N10G8S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 9 | 1 | 81 | K1N1G9S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 9 | 2 | 82 | K1N2G9S3P2EI | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 9 | 3 | 83 | K1N3G9S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 9 | 4 | 84 | K1N4G9S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 9 | 5 | 85 | K1N5G9S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 9 | 6 | 86 | K1N6G9S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 9 | 7 | 87 | K1N7G9S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 9 | 8 | 88 | K1N8G9S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 9 | 9 | 89 | K1N9G9S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 9 | 10 | 90 | K1N10G9S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 10 | 1 | 91 | K1N1G10S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 10 | 2 | 92 | K1N2G10S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 10 | 3 | 93 | K1N3G10S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 10 | 4 | 94 | K1N4G10S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 10 | 5 | 95 | K1N5G10S3P2EI | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 10 | 6 | 96 | K1N6G10S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 10 | 7 | 97 | K1N7G10S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 10 | 8 | 98 | K1N8G10S3P2EI | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 10 | 9 | 99 | K1N9G10S3P2EI | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Sala | S3EI | 10 | 10 | 100 | K1N10G10S3P2EI | 0 | 0 | 0 | Observar | 0 | 0 | 1 |

### Filas 1501 a 1600

| orden_en_curso | pasada | etapa | ambiente | ruta | fila | columna | grupo_P1 | neurona_P2 | votos | obstaculo | detectado | accion | sucia_antes | sucia_despues | fila_lista |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 1 | 1 | 1 | K1N1G1S1P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 1 | 2 | 2 | K1N2G1S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 1 | 3 | 3 | K1N3G1S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 1 | 4 | 4 | K1N4G1S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 1 | 5 | 5 | K1N5G1S1P2ED | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 1 | 6 | 6 | K1N6G1S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 1 | 7 | 7 | K1N7G1S1P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 1 | 8 | 8 | K1N8G1S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 1 | 9 | 9 | K1N9G1S1P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 1 | 10 | 10 | K1N10G1S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 2 | 1 | 11 | K1N1G2S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 2 | 2 | 12 | K1N2G2S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 2 | 3 | 13 | K1N3G2S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 2 | 4 | 14 | K1N4G2S1P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 2 | 5 | 15 | K1N5G2S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 2 | 6 | 16 | K1N6G2S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 2 | 7 | 17 | K1N7G2S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 2 | 8 | 18 | K1N8G2S1P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 2 | 9 | 19 | K1N9G2S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 2 | 10 | 20 | K1N10G2S1P2ED | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 3 | 1 | 21 | K1N1G3S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 3 | 2 | 22 | K1N2G3S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 3 | 3 | 23 | K1N3G3S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 3 | 4 | 24 | K1N4G3S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 3 | 5 | 25 | K1N5G3S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 3 | 6 | 26 | K1N6G3S1P2ED | 5 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 3 | 7 | 27 | K1N7G3S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 3 | 8 | 28 | K1N8G3S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 3 | 9 | 29 | K1N9G3S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 3 | 10 | 30 | K1N10G3S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 4 | 1 | 31 | K1N1G4S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 4 | 2 | 32 | K1N2G4S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 4 | 3 | 33 | K1N3G4S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 4 | 4 | 34 | K1N4G4S1P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 4 | 5 | 35 | K1N5G4S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 4 | 6 | 36 | K1N6G4S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 4 | 7 | 37 | K1N7G4S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 4 | 8 | 38 | K1N8G4S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 4 | 9 | 39 | K1N9G4S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 4 | 10 | 40 | K1N10G4S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 5 | 1 | 41 | K1N1G5S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 5 | 2 | 42 | K1N2G5S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 5 | 3 | 43 | K1N3G5S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 5 | 4 | 44 | K1N4G5S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 5 | 5 | 45 | K1N5G5S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 5 | 6 | 46 | K1N6G5S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 5 | 7 | 47 | K1N7G5S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 5 | 8 | 48 | K1N8G5S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 5 | 9 | 49 | K1N9G5S1P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 5 | 10 | 50 | K1N10G5S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 6 | 1 | 51 | K1N1G6S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 6 | 2 | 52 | K1N2G6S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 6 | 3 | 53 | K1N3G6S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 6 | 4 | 54 | K1N4G6S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 6 | 5 | 55 | K1N5G6S1P2ED | 5 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 6 | 6 | 56 | K1N6G6S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 6 | 7 | 57 | K1N7G6S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 6 | 8 | 58 | K1N8G6S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 6 | 9 | 59 | K1N9G6S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 6 | 10 | 60 | K1N10G6S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 7 | 1 | 61 | K1N1G7S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 7 | 2 | 62 | K1N2G7S1P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 7 | 3 | 63 | K1N3G7S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 7 | 4 | 64 | K1N4G7S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 7 | 5 | 65 | K1N5G7S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 7 | 6 | 66 | K1N6G7S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 7 | 7 | 67 | K1N7G7S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 7 | 8 | 68 | K1N8G7S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 7 | 9 | 69 | K1N9G7S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 7 | 10 | 70 | K1N10G7S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 8 | 1 | 71 | K1N1G8S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 8 | 2 | 72 | K1N2G8S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 8 | 3 | 73 | K1N3G8S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 8 | 4 | 74 | K1N4G8S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 8 | 5 | 75 | K1N5G8S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 8 | 6 | 76 | K1N6G8S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 8 | 7 | 77 | K1N7G8S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 8 | 8 | 78 | K1N8G8S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 8 | 9 | 79 | K1N9G8S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 8 | 10 | 80 | K1N10G8S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 9 | 1 | 81 | K1N1G9S1P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 9 | 2 | 82 | K1N2G9S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 9 | 3 | 83 | K1N3G9S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 9 | 4 | 84 | K1N4G9S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 9 | 5 | 85 | K1N5G9S1P2ED | 8 | 1 | 1 | Bloqueada | 1 | 1 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 9 | 6 | 86 | K1N6G9S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 9 | 7 | 87 | K1N7G9S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 9 | 8 | 88 | K1N8G9S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 9 | 9 | 89 | K1N9G9S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 9 | 10 | 90 | K1N10G9S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 0 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 10 | 1 | 91 | K1N1G10S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 10 | 2 | 92 | K1N2G10S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 10 | 3 | 93 | K1N3G10S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 10 | 4 | 94 | K1N4G10S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 10 | 5 | 95 | K1N5G10S1P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 10 | 6 | 96 | K1N6G10S1P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 10 | 7 | 97 | K1N7G10S1P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 10 | 8 | 98 | K1N8G10S1P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 10 | 9 | 99 | K1N9G10S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Cocina pequeña | S1ED | 10 | 10 | 100 | K1N10G10S1P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |

### Filas 1601 a 1700

| orden_en_curso | pasada | etapa | ambiente | ruta | fila | columna | grupo_P1 | neurona_P2 | votos | obstaculo | detectado | accion | sucia_antes | sucia_despues | fila_lista |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 1 | 1 | 1 | K1N1G1S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 1 | 2 | 2 | K1N2G1S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 1 | 3 | 3 | K1N3G1S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 1 | 4 | 4 | K1N4G1S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 1 | 5 | 5 | K1N5G1S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 1 | 6 | 6 | K1N6G1S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 1 | 7 | 7 | K1N7G1S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 1 | 8 | 8 | K1N8G1S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 1 | 9 | 9 | K1N9G1S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 1 | 10 | 10 | K1N10G1S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 2 | 1 | 11 | K1N1G2S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 2 | 2 | 12 | K1N2G2S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 2 | 3 | 13 | K1N3G2S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 2 | 4 | 14 | K1N4G2S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 2 | 5 | 15 | K1N5G2S2P2ED | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 2 | 6 | 16 | K1N6G2S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 2 | 7 | 17 | K1N7G2S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 2 | 8 | 18 | K1N8G2S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 2 | 9 | 19 | K1N9G2S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 2 | 10 | 20 | K1N10G2S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 3 | 1 | 21 | K1N1G3S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 3 | 2 | 22 | K1N2G3S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 3 | 3 | 23 | K1N3G3S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 3 | 4 | 24 | K1N4G3S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 3 | 5 | 25 | K1N5G3S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 3 | 6 | 26 | K1N6G3S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 3 | 7 | 27 | K1N7G3S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 3 | 8 | 28 | K1N8G3S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 3 | 9 | 29 | K1N9G3S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 3 | 10 | 30 | K1N10G3S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 4 | 1 | 31 | K1N1G4S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 4 | 2 | 32 | K1N2G4S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 4 | 3 | 33 | K1N3G4S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 4 | 4 | 34 | K1N4G4S2P2ED | 5 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 4 | 5 | 35 | K1N5G4S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 4 | 6 | 36 | K1N6G4S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 4 | 7 | 37 | K1N7G4S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 4 | 8 | 38 | K1N8G4S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 4 | 9 | 39 | K1N9G4S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 4 | 10 | 40 | K1N10G4S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 5 | 1 | 41 | K1N1G5S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 5 | 2 | 42 | K1N2G5S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 5 | 3 | 43 | K1N3G5S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 5 | 4 | 44 | K1N4G5S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 5 | 5 | 45 | K1N5G5S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 5 | 6 | 46 | K1N6G5S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 5 | 7 | 47 | K1N7G5S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 5 | 8 | 48 | K1N8G5S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 5 | 9 | 49 | K1N9G5S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 5 | 10 | 50 | K1N10G5S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 6 | 1 | 51 | K1N1G6S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 6 | 2 | 52 | K1N2G6S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 6 | 3 | 53 | K1N3G6S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 6 | 4 | 54 | K1N4G6S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 6 | 5 | 55 | K1N5G6S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 6 | 6 | 56 | K1N6G6S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 6 | 7 | 57 | K1N7G6S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 6 | 8 | 58 | K1N8G6S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 6 | 9 | 59 | K1N9G6S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 6 | 10 | 60 | K1N10G6S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 7 | 1 | 61 | K1N1G7S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 7 | 2 | 62 | K1N2G7S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 7 | 3 | 63 | K1N3G7S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 7 | 4 | 64 | K1N4G7S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 7 | 5 | 65 | K1N5G7S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 7 | 6 | 66 | K1N6G7S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 7 | 7 | 67 | K1N7G7S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 7 | 8 | 68 | K1N8G7S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 7 | 9 | 69 | K1N9G7S2P2ED | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 7 | 10 | 70 | K1N10G7S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 8 | 1 | 71 | K1N1G8S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 8 | 2 | 72 | K1N2G8S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 8 | 3 | 73 | K1N3G8S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 8 | 4 | 74 | K1N4G8S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 8 | 5 | 75 | K1N5G8S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 8 | 6 | 76 | K1N6G8S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 8 | 7 | 77 | K1N7G8S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 8 | 8 | 78 | K1N8G8S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 8 | 9 | 79 | K1N9G8S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 8 | 10 | 80 | K1N10G8S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 9 | 1 | 81 | K1N1G9S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 9 | 2 | 82 | K1N2G9S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 9 | 3 | 83 | K1N3G9S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 9 | 4 | 84 | K1N4G9S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 9 | 5 | 85 | K1N5G9S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 9 | 6 | 86 | K1N6G9S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 9 | 7 | 87 | K1N7G9S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 9 | 8 | 88 | K1N8G9S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 9 | 9 | 89 | K1N9G9S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 9 | 10 | 90 | K1N10G9S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 10 | 1 | 91 | K1N1G10S2P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 10 | 2 | 92 | K1N2G10S2P2ED | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 10 | 3 | 93 | K1N3G10S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 10 | 4 | 94 | K1N4G10S2P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 10 | 5 | 95 | K1N5G10S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 10 | 6 | 96 | K1N6G10S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 10 | 7 | 97 | K1N7G10S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 10 | 8 | 98 | K1N8G10S2P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 10 | 9 | 99 | K1N9G10S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 1 | S2ED | 10 | 10 | 100 | K1N10G10S2P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |

### Filas 1701 a 1800

| orden_en_curso | pasada | etapa | ambiente | ruta | fila | columna | grupo_P1 | neurona_P2 | votos | obstaculo | detectado | accion | sucia_antes | sucia_despues | fila_lista |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 1 | 1 | 1 | K1N1G1S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 1 | 2 | 2 | K1N2G1S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 1 | 3 | 3 | K1N3G1S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 1 | 4 | 4 | K1N4G1S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 1 | 5 | 5 | K1N5G1S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 1 | 6 | 6 | K1N6G1S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 1 | 7 | 7 | K1N7G1S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 1 | 8 | 8 | K1N8G1S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 1 | 9 | 9 | K1N9G1S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 1 | 10 | 10 | K1N10G1S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 2 | 1 | 11 | K1N1G2S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 2 | 2 | 12 | K1N2G2S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 2 | 3 | 13 | K1N3G2S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 2 | 4 | 14 | K1N4G2S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 2 | 5 | 15 | K1N5G2S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 2 | 6 | 16 | K1N6G2S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 2 | 7 | 17 | K1N7G2S3P2ED | 5 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 2 | 8 | 18 | K1N8G2S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 2 | 9 | 19 | K1N9G2S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 2 | 10 | 20 | K1N10G2S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 3 | 1 | 21 | K1N1G3S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 3 | 2 | 22 | K1N2G3S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 3 | 3 | 23 | K1N3G3S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 3 | 4 | 24 | K1N4G3S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 3 | 5 | 25 | K1N5G3S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 3 | 6 | 26 | K1N6G3S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 3 | 7 | 27 | K1N7G3S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 3 | 8 | 28 | K1N8G3S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 3 | 9 | 29 | K1N9G3S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 3 | 10 | 30 | K1N10G3S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 4 | 1 | 31 | K1N1G4S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 4 | 2 | 32 | K1N2G4S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 4 | 3 | 33 | K1N3G4S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 4 | 4 | 34 | K1N4G4S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 4 | 5 | 35 | K1N5G4S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 4 | 6 | 36 | K1N6G4S3P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 4 | 7 | 37 | K1N7G4S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 4 | 8 | 38 | K1N8G4S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 4 | 9 | 39 | K1N9G4S3P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 4 | 10 | 40 | K1N10G4S3P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 5 | 1 | 41 | K1N1G5S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 5 | 2 | 42 | K1N2G5S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 5 | 3 | 43 | K1N3G5S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 5 | 4 | 44 | K1N4G5S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 5 | 5 | 45 | K1N5G5S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 5 | 6 | 46 | K1N6G5S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 5 | 7 | 47 | K1N7G5S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 5 | 8 | 48 | K1N8G5S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 5 | 9 | 49 | K1N9G5S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 5 | 10 | 50 | K1N10G5S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 6 | 1 | 51 | K1N1G6S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 6 | 2 | 52 | K1N2G6S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 6 | 3 | 53 | K1N3G6S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 6 | 4 | 54 | K1N4G6S3P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 6 | 5 | 55 | K1N5G6S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 6 | 6 | 56 | K1N6G6S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 6 | 7 | 57 | K1N7G6S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 6 | 8 | 58 | K1N8G6S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 6 | 9 | 59 | K1N9G6S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 6 | 10 | 60 | K1N10G6S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 7 | 1 | 61 | K1N1G7S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 7 | 2 | 62 | K1N2G7S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 7 | 3 | 63 | K1N3G7S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 7 | 4 | 64 | K1N4G7S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 7 | 5 | 65 | K1N5G7S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 7 | 6 | 66 | K1N6G7S3P2ED | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 7 | 7 | 67 | K1N7G7S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 7 | 8 | 68 | K1N8G7S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 7 | 9 | 69 | K1N9G7S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 7 | 10 | 70 | K1N10G7S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 8 | 1 | 71 | K1N1G8S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 8 | 2 | 72 | K1N2G8S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 8 | 3 | 73 | K1N3G8S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 8 | 4 | 74 | K1N4G8S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 8 | 5 | 75 | K1N5G8S3P2ED | 4 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 8 | 6 | 76 | K1N6G8S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 8 | 7 | 77 | K1N7G8S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 8 | 8 | 78 | K1N8G8S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 8 | 9 | 79 | K1N9G8S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 8 | 10 | 80 | K1N10G8S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 9 | 1 | 81 | K1N1G9S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 9 | 2 | 82 | K1N2G9S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 9 | 3 | 83 | K1N3G9S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 9 | 4 | 84 | K1N4G9S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 9 | 5 | 85 | K1N5G9S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 9 | 6 | 86 | K1N6G9S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 9 | 7 | 87 | K1N7G9S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 9 | 8 | 88 | K1N8G9S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 9 | 9 | 89 | K1N9G9S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 9 | 10 | 90 | K1N10G9S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 10 | 1 | 91 | K1N1G10S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 10 | 2 | 92 | K1N2G10S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 10 | 3 | 93 | K1N3G10S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 10 | 4 | 94 | K1N4G10S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 10 | 5 | 95 | K1N5G10S3P2ED | 0 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 10 | 6 | 96 | K1N6G10S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 10 | 7 | 97 | K1N7G10S3P2ED | 3 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 10 | 8 | 98 | K1N8G10S3P2ED | 2 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 10 | 9 | 99 | K1N9G10S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |
| Limpiar la casa | 3 | Verificar cierre | Baño 2 | S3ED | 10 | 10 | 100 | K1N10G10S3P2ED | 1 | 0 | 0 | Observar | 0 | 0 | 1 |

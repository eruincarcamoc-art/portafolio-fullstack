# -*- coding: utf-8 -*-
# Revisión automática básica por lección: (etiqueta, expresión regular, mínimo de coincidencias).
# Se aplica al código del estudiante sin comentarios de bloque. Cada solución de referencia debe pasarlas todas.

I = "(?i)"

CHECKS = {
    "1.1": [
        ("Usa `SELECT ... FROM clientes`", I + r"\bselect\b[\s\S]*\bfrom\s+clientes\b", 1),
        ("Termina la sentencia con `;`", r";", 1),
        ("Usa los alias `cliente` y `proxima_edad`", I + r"\bas\s+(cliente|proxima_edad)\b", 2),
        ("Calcula `edad + 1`", I + r"\bedad\s*\+\s*1\b", 1),
    ],
    "1.2": [
        ("Filtra con `WHERE`", I + r"\bwhere\b", 1),
        ("Combina condiciones con `AND`", I + r"\band\b", 1),
    ],
    "1.3": [
        ("Usa `IN`", I + r"\bin\s*\(", 1),
        ("Usa `BETWEEN`", I + r"\bbetween\b", 1),
        ("Usa `IS NULL`", I + r"\bis\s+null\b", 1),
        ("Usa `LIKE`", I + r"\blike\b", 1),
    ],
    "2.1": [
        ("Ordena con `ORDER BY`", I + r"\border\s+by\b", 2),
        ("Limita con `LIMIT`", I + r"\blimit\b", 2),
        ("Usa `DESC`", I + r"\bdesc\b", 1),
    ],
    "2.2": [
        ("Usa `COUNT`, `SUM` y `AVG`", I + r"\b(count|sum|avg)\s*\(", 3),
        ("Usa `ROUND`", I + r"\bround\s*\(", 1),
        ("Usa `UPPER` y `LENGTH`", I + r"\b(upper|length)\s*\(", 2),
    ],
    "3.1": [
        ("Agrupa con `GROUP BY`", I + r"\bgroup\s+by\b", 2),
        ("Usa `COUNT`", I + r"\bcount\s*\(", 2),
    ],
    "3.2": [
        ("Filtra grupos con `HAVING`", I + r"\bhaving\b", 2),
        ("Filtra filas con `WHERE`", I + r"\bwhere\b", 1),
        ("Agrupa con `GROUP BY`", I + r"\bgroup\s+by\b", 2),
    ],
    "4.1": [
        ("Usa `JOIN ... ON`", I + r"\bjoin\b[\s\S]*?\bon\b", 2),
        ("Une `detalle` con `productos`", I + r"\bjoin\s+productos\b", 1),
    ],
    "4.2": [
        ("Usa `LEFT JOIN`", I + r"\bleft\s+(outer\s+)?join\b", 2),
        ("Busca las filas sin pareja con `IS NULL`", I + r"\bis\s+null\b", 1),
        ("Agrupa con `GROUP BY`", I + r"\bgroup\s+by\b", 1),
    ],
    "5.1": [
        ("Usa una subconsulta", I + r"\(\s*select\b", 2),
        ("Usa `IN` con la subconsulta", I + r"\bin\s*\(\s*select\b", 1),
    ],
    "5.2": [
        ("Usa `CASE ... END`", I + r"\bcase\b[\s\S]*?\bend\b", 3),
        ("Usa `WHEN ... THEN`", I + r"\bwhen\b[\s\S]*?\bthen\b", 3),
        ("Usa `SUM` con `CASE`", I + r"\bsum\s*\(\s*case\b", 2),
    ],
    "6.1": [
        ("Usa `INSERT INTO`", I + r"\binsert\s+into\b", 1),
        ("Usa `UPDATE ... SET`", I + r"\bupdate\b[\s\S]*?\bset\b", 1),
        ("Usa `DELETE FROM` con `WHERE`", I + r"\bdelete\s+from\b[\s\S]*?\bwhere\b", 1),
    ],
    "6.2": [
        ("Usa `CREATE TABLE resenas`", I + r"\bcreate\s+table\s+resenas\b", 1),
        ("Declara una clave primaria", I + r"\bprimary\s+key\b", 1),
        ("Usa `NOT NULL`", I + r"\bnot\s+null\b", 2),
        ("Usa `CHECK`", I + r"\bcheck\s*\(", 1),
        ("Usa `UNIQUE`", I + r"\bunique\b", 1),
        ("Usa `REFERENCES` (clave foránea)", I + r"\breferences\b", 1),
    ],
    "7.1": [
        ("Crea índices con `CREATE INDEX`", I + r"\bcreate\s+(unique\s+)?index\b", 3),
        ("Crea un índice `UNIQUE`", I + r"\bcreate\s+unique\s+index\b", 1),
    ],
    "7.2": [
        ("Abre transacciones con `BEGIN` (dos veces)", I + r"\bbegin\b", 2),
        ("Confirma con `COMMIT`", I + r"\bcommit\b", 1),
        ("Deshace con `ROLLBACK`", I + r"\brollback\b", 1),
    ],
    "8.1": [
        ("Crea la vista con `CREATE VIEW`", I + r"\bcreate\s+view\s+v_pedidos_total\b", 1),
        ("Usa una CTE con `WITH`", I + r"\bwith\s+\w+\s+as\s*\(", 1),
        ("Une las tablas con `JOIN`", I + r"\bjoin\b", 3),
    ],
    "8.2": [
        ("Pagina con `LIMIT` y `OFFSET`", I + r"\blimit\b[\s\S]*?\boffset\b", 1),
        ("Busca con `LIKE`", I + r"\blike\b", 1),
        ("Ordena con `ORDER BY`", I + r"\border\s+by\b", 2),
    ],
    "8.3": [
        ("Crea las tres tablas", I + r"\bcreate\s+table\b", 3),
        ("Usa `CHECK`", I + r"\bcheck\s*\(", 2),
        ("Usa claves foráneas (`REFERENCES`)", I + r"\breferences\b", 2),
        ("Inserta datos", I + r"\binsert\s+into\b", 3),
        ("Une tablas y agrupa en el reporte", I + r"\bgroup\s+by\b", 1),
        ("Calcula los ingresos con `SUM`", I + r"\bsum\s*\(", 1),
        ("Une las tablas del reporte con `JOIN`", I + r"\bjoin\b", 2),
    ],
}

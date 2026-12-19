#!/usr/bin/env python3
"""Verificador independiente (cero dependencias) del testigo de R(B_64, B_65) >= 259 (N = 258).

Construye el grafo completo de 258 vértices desde A y B y comprueba por fuerza bruta
las 33.153 aristas:
  - Ninguna arista roja tiene >= 64 vecinos rojos comunes (sin B_64 rojo).
  - Ninguna arista azul tiene >= 65 vecinos azules comunes (sin B_65 azul).
"""
import json, os, sys

def verify(path):
    data = json.load(open(path))
    m = data["m"]
    N = data["N"]
    A = data["A"]
    B = data["B"]
    assert m == 129 and N == 258, "Dimensiones inesperadas"
    A_set, B_set = set(A), set(B)
    assert len(A) == 64 and len(A_set) == 64 and 0 not in A_set and all(1 <= d < m for d in A_set), "A invalido"
    assert all((m - d) % m in A_set for d in A_set), "A no es simetrico mod 129"
    assert len(B) == 64 and len(B_set) == 64 and all(0 <= x < m for x in B_set), "B invalido"

    # Bitmasks de adyacencia roja (R) y azul (Bl) para los 258 vertices
    R = [0] * N
    for i in range(m):
        for j in range(m):
            if i != j:
                d = (j - i) % m
                if d in A_set:
                    R[i] |= (1 << j)
                else:
                    R[m + i] |= (1 << (m + j))
            d = (j - i) % m
            if d in B_set:
                R[i] |= (1 << (m + j))
                R[m + j] |= (1 << i)

    all_mask = (1 << N) - 1
    Bl = [0] * N
    for u in range(N):
        assert ((R[u] >> u) & 1) == 0, "Diagonal no nula"
        Bl[u] = (all_mask ^ R[u]) & ~(1 << u)
        for v in range(u + 1, N):
            assert ((R[u] >> v) & 1) == ((R[v] >> u) & 1), "Matriz no simetrica"

    red_degs = {R[u].bit_count() for u in range(N)}
    blue_degs = {Bl[u].bit_count() for u in range(N)}

    max_red_book = 0
    max_blue_book = 0
    red_edges = 0
    blue_edges = 0
    red_violations = 0
    blue_violations = 0

    for u in range(N):
        ru = R[u]
        bu = Bl[u]
        for v in range(u + 1, N):
            if (ru >> v) & 1:
                red_edges += 1
                cn = (ru & R[v]).bit_count()
                if cn > max_red_book:
                    max_red_book = cn
                if cn >= 64:
                    red_violations += 1
            else:
                blue_edges += 1
                cn = (bu & Bl[v]).bit_count()
                if cn > max_blue_book:
                    max_blue_book = cn
                if cn >= 65:
                    blue_violations += 1

    assert red_edges + blue_edges == N * (N - 1) // 2
    ok = (red_violations == 0 and blue_violations == 0 and max_red_book <= 63 and max_blue_book <= 64)

    print(f"Grafo verificado: N={N} vertices, {red_edges + blue_edges} aristas ({red_edges} rojas, {blue_edges} azules)")
    print(f"Grados rojos: {sorted(red_degs)} | Grados azules: {sorted(blue_degs)}")
    print(f"Max libro ROJO (tope <= 63, sin B_64): {max_red_book} (violaciones={red_violations})")
    print(f"Max libro AZUL (tope <= 64, sin B_65): {max_blue_book} (violaciones={blue_violations})")
    print("RESULTADO:", "CERTIFICADO VALIDO R(B_64, B_65) >= 259" if ok else "FALLA")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    p = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "testigo_R_B64_B65_N258.json")
    verify(p)

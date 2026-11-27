# -*- coding: utf-8 -*-



BRANCO = "B"          # símbolo branco (☐ no JFLAP)
ESTADO_INICIAL = "q5"
ESTADOS_FINAIS = {"q6", "q12", "q15"}

# ---------------------------------------------------------------------------
# Função de transição δ
# ---------------------------------------------------------------------------
B = BRANCO
transicoes = {
    # --- Seleção da operação (lê o 1º símbolo da fita 1) -------------------
    ("q5", "A", B): ("q0",  "A", B, "R", "S"),    # AND
    ("q5", "O", B): ("q7",  "O", B, "R", "S"),    # OR
    ("q5", "X", B): ("q13", "X", B, "R", "S"),    # XOR

    # --- Bloco AND ----------------------------------------------------------
    ("q0", "0", B): ("q1", "y", B, "R", "S"),
    ("q0", "1", B): ("q1", "x", B, "R", "S"),
    ("q0", "#", B): ("q6", B,   B, "R", "S"),
    ("q1", "0", B): ("q1", "0", B, "R", "S"),
    ("q1", "1", B): ("q1", "1", B, "R", "S"),
    ("q1", "#", B): ("q3", "#", B, "R", "S"),
    ("q1", B,   B): ("q6", B,   B, "R", "S"),
    ("q3", "x", B): ("q3", B,   B, "R", "S"),
    ("q3", "y", B): ("q3", B,   B, "R", "S"),
    ("q3", B,   B): ("q3", B,   B, "R", "S"),
    ("q3", "1", B): ("q2", "x", B, "L", "S"),
    ("q3", "0", B): ("q4", "y", B, "L", "S"),
    ("q2", "0", B): ("q2", "0", B, "L", "S"),
    ("q2", "1", B): ("q2", "1", B, "L", "S"),
    ("q2", "#", B): ("q2", "#", B, "L", "S"),
    ("q2", B,   B): ("q2", B,   B, "L", "S"),
    ("q2", "y", B): ("q0", B, "0", "R", "R"),
    ("q2", "x", B): ("q0", B, "1", "R", "R"),
    ("q4", "0", B): ("q4", "0", B, "L", "S"),
    ("q4", "1", B): ("q4", "1", B, "L", "S"),
    ("q4", "#", B): ("q4", "#", B, "L", "S"),
    ("q4", B,   B): ("q4", B,   B, "L", "S"),
    ("q4", "x", B): ("q0", B, "0", "R", "R"),
    ("q4", "y", B): ("q0", B, "0", "R", "R"),

    # --- Bloco OR -----------------------------------------------------------
    ("q7",  "0", B): ("q8",  "y", B, "R", "S"),
    ("q7",  "1", B): ("q8",  "x", B, "R", "S"),
    ("q7",  "#", B): ("q12", B,   B, "R", "S"),
    ("q8",  "0", B): ("q8",  "0", B, "R", "S"),
    ("q8",  "1", B): ("q8",  "1", B, "R", "S"),
    ("q8",  "#", B): ("q9",  "#", B, "R", "S"),
    ("q8",  B,   B): ("q12", B,   B, "R", "S"),
    ("q9",  "x", B): ("q9",  B,   B, "R", "S"),
    ("q9",  "y", B): ("q9",  B,   B, "R", "S"),
    ("q9",  B,   B): ("q9",  B,   B, "R", "S"),
    ("q9",  "0", B): ("q11", "y", B, "L", "S"),
    ("q9",  "1", B): ("q10", "x", B, "L", "S"),
    ("q11", "0", B): ("q11", "0", B, "L", "S"),
    ("q11", "1", B): ("q11", "1", B, "L", "S"),
    ("q11", "#", B): ("q11", "#", B, "L", "S"),
    ("q11", B,   B): ("q11", B,   B, "L", "S"),
    ("q11", "y", B): ("q7",  B, "0", "R", "R"),
    ("q11", "x", B): ("q7",  B, "1", "R", "R"),
    ("q10", "0", B): ("q10", "0", B, "L", "S"),
    ("q10", "1", B): ("q10", "1", B, "L", "S"),
    ("q10", "#", B): ("q10", "#", B, "L", "S"),
    ("q10", B,   B): ("q10", B,   B, "L", "S"),
    ("q10", "y", B): ("q7",  B, "1", "R", "R"),
    ("q10", "x", B): ("q7",  B, "1", "R", "R"),

    # --- Bloco XOR ----------------------------------------------------------
    ("q13", "0", B): ("q14", "y", B, "R", "S"),
    ("q13", "1", B): ("q14", "x", B, "R", "S"),
    ("q13", "#", B): ("q15", B,   B, "R", "S"),
    ("q14", "0", B): ("q14", "0", B, "R", "S"),
    ("q14", "1", B): ("q14", "1", B, "R", "S"),
    ("q14", "#", B): ("q16", "#", B, "R", "S"),
    ("q14", B,   B): ("q15", B,   B, "R", "S"),
    ("q16", "x", B): ("q16", B,   B, "R", "S"),
    ("q16", "y", B): ("q16", B,   B, "R", "S"),
    ("q16", B,   B): ("q16", B,   B, "R", "S"),
    ("q16", "0", B): ("q17", "y", B, "L", "S"),
    ("q16", "1", B): ("q18", "x", B, "L", "S"),
    ("q17", "0", B): ("q17", "0", B, "L", "S"),
    ("q17", "1", B): ("q17", "1", B, "L", "S"),
    ("q17", "#", B): ("q17", "#", B, "L", "S"),
    ("q17", B,   B): ("q17", B,   B, "L", "S"),
    ("q17", "y", B): ("q13", B, "0", "R", "R"),
    ("q17", "x", B): ("q13", B, "1", "R", "R"),
    ("q18", "0", B): ("q18", "0", B, "L", "S"),
    ("q18", "1", B): ("q18", "1", B, "L", "S"),
    ("q18", "#", B): ("q18", "#", B, "L", "S"),
    ("q18", B,   B): ("q18", B,   B, "L", "S"),
    ("q18", "x", B): ("q13", B, "0", "R", "R"),
    ("q18", "y", B): ("q13", B, "1", "R", "R"),
}


# ---------------------------------------------------------------------------
# Simulador
# ---------------------------------------------------------------------------
class MaquinaTuring2Fitas:
    def __init__(self, delta, estado_inicial, estados_finais, branco=BRANCO):
        self.delta = delta
        self.estado_inicial = estado_inicial
        self.estados_finais = estados_finais
        self.branco = branco
        self.reiniciar("")

    def reiniciar(self, entrada):
        self.fita1 = list(entrada) if entrada else [self.branco]
        self.fita2 = [self.branco]
        self.estado = self.estado_inicial
        self.cabeca1 = 0
        self.cabeca2 = 0
        self.passos = 0

    # leitura/escrita com expansão automática da fita à direita
    def _ler(self, fita, pos):
        while pos >= len(fita):
            fita.append(self.branco)
        return fita[pos]

    def _escrever(self, fita, pos, simbolo):
        while pos >= len(fita):
            fita.append(self.branco)
        fita[pos] = simbolo

    @staticmethod
    def _mover(pos, direcao):
        return pos + {"R": 1, "L": -1, "S": 0}[direcao]

    def configuracao(self):
        """Mostra fitas, estado e posições das cabeças."""
        def fmt(fita, cab):
            n = max(len(fita), cab + 1)
            fita = fita + [self.branco] * (n - len(fita))
            return "".join(f"[{s}]" if i == cab else f" {s} "
                           for i, s in enumerate(fita))
        return (f"passo {self.passos:3d} | estado={self.estado:<4} | "
                f"cab1={self.cabeca1} cab2={self.cabeca2}\n"
                f"   F1: {fmt(self.fita1, self.cabeca1)}\n"
                f"   F2: {fmt(self.fita2, self.cabeca2)}")

    def passo(self):
        """Executa uma transição. Retorna False se não há transição (parada)."""
        x1 = self._ler(self.fita1, self.cabeca1)
        x2 = self._ler(self.fita2, self.cabeca2)
        chave = (self.estado, x1, x2)
        if chave not in self.delta:
            return False
        novo, y1, y2, d1, d2 = self.delta[chave]
        self._escrever(self.fita1, self.cabeca1, y1)
        self._escrever(self.fita2, self.cabeca2, y2)
        self.cabeca1 = self._mover(self.cabeca1, d1)
        self.cabeca2 = self._mover(self.cabeca2, d2)
        if self.cabeca1 < 0 or self.cabeca2 < 0:
            raise RuntimeError("Cabeça saiu do limite esquerdo da fita.")
        self.estado = novo
        self.passos += 1
        return True

    def executar(self, entrada, verbose=False, max_passos=10_000):
        self.reiniciar(entrada)
        if verbose:
            print(self.configuracao())
        while self.estado not in self.estados_finais:
            if self.passos >= max_passos:
                return False, "limite de passos excedido (possível laço infinito)"
            if not self.passo():
                return False, f"travou no estado {self.estado} (rejeitada)"
            if verbose:
                print(self.configuracao())
        return True, self.resultado()

    def resultado(self):
        """Conteúdo da fita 2 (sem brancos)."""
        return "".join(s for s in self.fita2 if s != self.branco)


# ---------------------------------------------------------------------------
if __name__ == "__main__":
    mt = MaquinaTuring2Fitas(transicoes, ESTADO_INICIAL, ESTADOS_FINAIS)

    entrada = input("Entrada (ex.: X101#110): ").strip()
    ver = input("Mostrar passo a passo? (s/n): ").strip().lower() == "s"

    aceita, saida = mt.executar(entrada, verbose=ver)
    print()
    if aceita:
        print(f"Entrada ACEITA em {mt.passos} passos.")
        print(f"Estado final : {mt.estado}")
        print(f"Fita 1       : {''.join(mt.fita1)}")
        print(f"Fita 2 (res.): {saida}")
    else:
        print(f"Entrada REJEITADA: {saida}")

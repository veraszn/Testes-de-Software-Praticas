// Um teste por vez: escreva, veja falhar, faça passar, refatore. Depois, o próximo.
import { describe, test, expect } from "vitest";
import { calcularMulta } from "../src/multa.js";

describe("calcularMulta", () => {
  // Ciclo 1 (pronto para começar): rode "npm run tdd" e veja este teste FALHAR.
  test("devolução no prazo não tem multa", () => {
    expect(calcularMulta({ diasAtraso: 0 })).toBe(0);
  });

  // Seus próximos testes aqui, um de cada vez.
});

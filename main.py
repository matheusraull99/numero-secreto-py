#!/usr/bin/env python3
import random

def jogar(minv=1, maxv=100):
    secreto = random.randint(minv, maxv)
    tentativas, max_t = 0, 7
    print(f"\n=== Número Secreto === ({minv}–{maxv}, até {max_t} tentativas)")
    while tentativas < max_t:
        try:
            n = int(input(f"Tentativa {tentativas+1}/{max_t}: "))
        except ValueError: print("Digite um número"); continue
        tentativas += 1
        diff = abs(n - secreto)
        if n == secreto:
            print(f"🎉 Acertou em {tentativas} tentativa(s)!")
            return True
        dica = "🔥 Muito quente" if diff<=5 else "🌡 Quente" if diff<=15 else "❄ Frio" if diff<=30 else "🧊 Muito frio"
        seta = "⬆" if n < secreto else "⬇"
        print(f"  {seta} {dica} (diff={diff})")
    print(f"💀 Game over! Era {secreto}")
    return False

if __name__ == "__main__":
    while True:
        jogar()
        if input("\nJogar de novo? (s/n): ").lower() != "s": break

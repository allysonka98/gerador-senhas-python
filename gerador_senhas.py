import random
import string

def gerar_senha(tamanho):
    caracteres = string.ascii_letters + string.digits + string.punctuation
    senha = ''.join(random.choice(caracteres) for _ in range(tamanho))
    return senha

def main():
    print("🔐 Gerador de Senhas Seguras 🔐")

    try:
        tamanho = int(input("Digite o tamanho da senha: "))

        if tamanho < 4:
            print("⚠️ O tamanho deve ser pelo menos 4 caracteres.")
            return

        senha = gerar_senha(tamanho)
        print(f"\n✅ Senha gerada com sucesso:\n{senha}")

    except ValueError:
        print("❌ Por favor, digite um número válido.")

if __name__ == "__main__":
    main()

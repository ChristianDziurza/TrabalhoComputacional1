import math
from math import *
import os


def lerArquivo(arquivo):
    try:
        with open(arquivo, 'r') as f:
            linhas = f.readlines()
            linhas = [linha.strip() for linha in linhas if linha.strip()]
            return linhas
    except Exception as e:
        print(f'Erro ao abrir o arquivo: {e}')
        return None


def Funcao(x, expr):
    try:
        ambiente = {
            'x': x,
            'sin': math.sin,
            'cos': math.cos,
            'tan': math.tan,
            'log': math.log,
            'log10': math.log10,
            'exp': math.exp,
            'sqrt': math.sqrt,
            'pi': math.pi,
            'e': math.e,
            'abs': abs,
            'pow': pow
        }
        return eval(expr, {"__builtins__": {}}, ambiente)

    except Exception as e:
        print("Erro")
        return None


def Bisseccao(funcao_str, a, b, delta, n, arquivo_saida=None):
    k = 0
    meio = 0

    fa = Funcao(a, funcao_str)
    fb = Funcao(b, funcao_str)




    resultados = []

    while (abs(b - a) > delta and k < n):
        k += 1
        meio = (a + b) / 2
        fmeio = Funcao(meio, funcao_str)



        fa = Funcao(a, funcao_str)

        resultado_iteracao = {
            'iteracao': k,
            'a': a,
            'b': b,
            'meio': meio,
            'f_a': fa,
            'f_meio': fmeio,
            'erro': abs(b - a)
        }
        resultados.append(resultado_iteracao)


        if fa * fmeio < 0:
            b = meio
        else:
            a = meio
        print("\n")

    print("\n")
    if k == n:
        print(f"Número máximo de iterações ({n}) atingido")


    return {
        'raiz': meio,
        'f_raiz': Funcao(meio, funcao_str),
        'erro_final': abs(b - a),
        'iteracoes': k,
        'resultados': resultados
    }


def MIL(funcao, phi, x0, delta, n, arquivo_saida=None):
    k = 0
    x_atual = x0
    resultados = []

    fx0 = Funcao(x0, funcao)


    if abs(fx0) < delta:
        return {
            'raiz': x0,
            'f_raiz': fx0,
            'erro_final': 0,
            'iteracoes': 0,
            'resultados': []
        }

    k = 1

    while k <= n:
        xk = Funcao(x_atual, phi)


        fx_novo = Funcao(xk, funcao)


        diferenca = abs(xk - x_atual)

        resultado_iteracao = {
            'iteracao': k,
            'x_anterior': x_atual,
            'x_atual': xk,
            'f_x_atual': fx_novo,
            'diferenca': diferenca
        }
        resultados.append(resultado_iteracao)

        if abs(fx_novo) < delta or diferenca < delta:
            break

        x_atual = xk
        k += 1

    return {
        'raiz': xk,
        'f_raiz': fx_novo,
        'erro_final': diferenca,
        'iteracoes': k,
        'resultados': resultados
    }

def Newton(funcao, derivada, x0, delta, n, arquivo_saida=None):
    resultados = []
    fx0 = Funcao(x0, funcao)
    if abs(fx0) > delta:
        k = 1
        xant = x0
        flinha = Funcao(xant, derivada)


        xi = xant - (fx0/flinha)

        fx0 = Funcao(xi, funcao)


        resultado_iteracao = {
            'iteracao': k,
            'x_anterior': xant,
            'x_atual': xi,
            'f_x_anterior' : Funcao(xant, funcao),
            'f(x)_atual' : fx0,
            'derivada' : flinha,
            'diferenca' : abs(xi - xant)
        }

        resultados.append(resultado_iteracao)

        while (abs(fx0) > delta and abs(xi - xant) > delta and k < n):
            k += 1
            xant = xi
            flinha = Funcao(xant, derivada)
            xi = xant - (fx0/flinha)
            fx0 = Funcao(xi, funcao)

            resultado_iteracao = {
                'iteracao': k,
                'x_anterior': xant,
                'x_atual': xi,
                'f_x_anterior': Funcao(xant, funcao),
                'f(x)_atual': fx0,
                'derivada': flinha,
                'diferenca': abs(xi - xant)
            }

            resultados.append(resultado_iteracao)
        raiz = xi
    else:
        raiz = x0
        fx0 = Funcao(x0, funcao)
    return {
        'raiz': raiz,
        'f_raiz': fx0,
        'erro_final': abs(xi - xant) if 'x_i' in locals() else 0,
        'iteracoes': k if 'k' in locals() else 0,
        'resultados': resultados
    }

def Secante(funcao, x0, x1, delta, n, arquivo_saida=None):
    resultados = []
    fx0 = Funcao(x0, funcao)
    fx1 = Funcao(x1, funcao)

    if abs(fx0) < delta:
        return {
            'raiz': x0,
            'f_raiz': fx0,
            'erro_final': 0,
            'iteracoes': 0,
            'resultados': []
        }
    if abs(fx1) < delta or abs(x1 - x0) < delta:
        return {
            'raiz': x1,
            'f_raiz': fx1,
            'erro_final': 0,
            'iteracoes': 0,
            'resultados': []
        }
    k = 1

    xant = x0
    xatual = x1
    fant = fx0
    fatual = fx1

    while k < n:
        if fatual - fant == 0:
            break

        x2 = xatual - (fatual * (xatual - xant)) / (fatual - fant)

        fx2 = Funcao(x2, funcao)

        resultado_iteracao = {
            'iteracao': k,
            'x0': xant,
            'x1': xatual,
            'x2': x2,
            'f(x0)': fant,
            'f(x1)': fatual,
            'f(x2)': fx2,
            'diferenca': abs(x2 - xatual)
        }

        resultados.append(resultado_iteracao)


        if abs(fx2) < delta or abs(x2 - xatual) < delta or k > n:
            break

        xant = xatual
        xatual = x2
        fant = fatual
        fatual = fx2

        k += 1
    raiz = x2

    return {
        'raiz': raiz,
        'f_raiz': fx2,
        'erro_final': abs(x2 - xatual),
        'iteracoes': k,
        'resultados': resultados
    }


def RegulaFalsi(funcao_str, a, b, delta1, delta2, n, arquivo_saida=None):
    resultados = []
    fa = Funcao(a, funcao_str)
    fb = Funcao(b, funcao_str)

    if fa is None or fb is None:
        return None


    if fa * fb >= 0:
        return None

    if abs(b - a) < delta1:
        raiz = (a + b) / 2
        return {
            'raiz': raiz,
            'f_raiz': Funcao(raiz, funcao_str),
            'erro_final': abs(b - a),
            'iteracoes': 0,
            'resultados': []
        }

    if abs(fa) < delta2:
        return {
            'raiz': a,
            'f_raiz': fa,
            'erro_final': 0,
            'iteracoes': 0,
            'resultados': []
        }
    if abs(fb) < delta2:
        return {
            'raiz': b,
            'f_raiz': fb,
            'erro_final': 0,
            'iteracoes': 0,
            'resultados': []
        }

    k = 1
    a_atual = a
    b_atual = b
    fa_atual = fa
    fb_atual = fb

    while k <= n:

        x = (a_atual * fb_atual - b_atual * fa_atual) / (fb_atual - fa_atual)

        fx = Funcao(x, funcao_str)

        if fx is None:
            print(f"Erro ao calcular f(x) na iteração {k}")
            break

        resultado_iteracao = {
            'iteracao': k,
            'a': a_atual,
            'b': b_atual,
            'x': x,
            'f(a)': fa_atual,
            'f(b)': fb_atual,
            'f(x)': fx,
            'erro': abs(b_atual - a_atual)
        }

        resultados.append(resultado_iteracao)


        if abs(fx) < delta2:
            raiz = x
            break


        if fa_atual * fx < 0:
            b_atual = x
            fb_atual = fx
        else:
            a_atual = x
            fa_atual = fx

        if abs(b_atual - a_atual) < delta1:
            raiz = (a_atual + b_atual) / 2
            break

        k += 1

    if k > n:
        raiz = x
        print(f"Número máximo de iterações ({n}) atingido")

    return {
        'raiz': raiz,
        'f_raiz': fx,
        'erro_final': abs(b_atual - a_atual),
        'iteracoes': k,
        'resultados': resultados
    }


def salvar_resultados_txt(resultadosBisseccao, resultadosMil, resultadosNewton, resultadosSecante, resultadoRegulaFalsi, nome_arquivo="resultados_comparacao.txt"):

    with open(nome_arquivo, 'w', encoding='utf-8') as f:


        if resultadosBisseccao:
            f.write("Método da Bissecção\n")
            f.write("=" * 30 + "\n")

            f.write("Tabela de Iterações\n\n")
            f.write(f"{'Iteracao':<12} {'a':<12} {'b':<12} {'meio':<12} {'f(a)':<12} {'f(meio)':<12} {'Erro':<12}\n")
            f.write("=" * 87 + "\n")

            for res in resultadosBisseccao['resultados']:
                f.write(f"{res['iteracao']:<12} {res['a']:<12.6f} {res['b']:<12.6f} {res['meio']:<12.6f} "
                        f"{res['f_a']:<12.6f} {res['f_meio']:<12.6f} {res['erro']:<12.6f}\n")

            f.write("\nResultado\n")
            f.write(f"Raiz: {resultadosBisseccao['raiz']:.6f}\n")
            f.write(f"f(raiz): {resultadosBisseccao['f_raiz']:.6f}\n")
            f.write(f"Erro final: {resultadosBisseccao['erro_final']:.6f}\n")
            f.write(f"Quantia de iteracoes: {resultadosBisseccao['iteracoes']}\n\n")

        if resultadosMil:
            f.write("\nMétodo Mil\n")
            f.write("=" * 30 + "\n")
            f.write("Tabela de Iterações\n\n")
            f.write(f"{'Iteracao':<12} {'xAnterior':<12} {'xAtual':<12} {'f(xAtual)':<12} {'|Δx|':<12}\n")
            f.write("=" * 60 + "\n")

            for res in resultadosMil['resultados']:
                f.write(f"{res['iteracao']:<12} {res['x_anterior']:<12.6f} {res['x_atual']:<12.6f} "
                        f"{res['f_x_atual']:<12.6f} {res['diferenca']:<12.6f}\n")

            f.write("\nResultado\n")
            f.write(f"Raiz: {resultadosMil['raiz']:.6f}\n")
            f.write(f"f(raiz): {resultadosMil['f_raiz']:.6f}\n")
            f.write(f"Erro final: {resultadosMil['erro_final']:.6f}\n")
            f.write(f"Quantia de iteracoes: {resultadosMil['iteracoes']}\n\n")

        if resultadosNewton:
            f.write("\nMétodo Newton\n")
            f.write("=" * 30 + "\n")
            f.write("Tabela de Iterações\n\n")
            f.write(f"{'Iteracao':<12} {'xAnterior':<12} {'xAtual':<12} {'derivada':<12} {'f(xAtual)':<12} {'|Δx|':<12}\n")
            f.write("=" * 86 + "\n")

            for res in resultadosNewton['resultados']:
                f.write(f"{res['iteracao']:<12} {res['x_anterior']:<12.6f} {res['x_atual']:<12.6f} "
                        f"{res['f(x)_atual']:<12.6f} {res['derivada']:<12.6f} {res['diferenca']:<12.6f}\n")

            f.write("\nResultado\n")
            f.write(f"Raiz: {resultadosNewton['raiz']:.6f}\n")
            f.write(f"f(raiz): {resultadosNewton['f_raiz']:.6f}\n")
            f.write(f"Erro final: {resultadosNewton['erro_final']:.6f}\n")
            f.write(f"Quantia de iteracoes: {resultadosNewton['iteracoes']}\n\n")

        if resultadosSecante:
            f.write("\nMétodo Secante\n")
            f.write("=" * 30 + "\n")
            f.write("Tabela de Iterações\n\n")
            f.write(f"{'Iteracao':<12} {'x0':<12} {'x1':<12} {'x2':<12} {'f(x2)':<12} {'|Δx|':<12}\n")
            f.write("=" * 86 + "\n")

            for res in resultadosSecante['resultados']:
                f.write(f"{res['iteracao']:<12} {res['x0']:<12.6f} {res['x1']:<12.6f} "
                        f"{res['x2']:<12.6f} {res['f(x2)']:<12.6f} {res['diferenca']:<12.6f}\n")

            f.write("\nResultado\n")
            f.write(f"Raiz: {resultadosSecante['raiz']:.6f}\n")
            f.write(f"f(raiz): {resultadosSecante['f_raiz']:.6f}\n")
            f.write(f"Erro final: {resultadosSecante['erro_final']:.6f}\n")
            f.write(f"Quantia de iteracoes: {resultadosSecante['iteracoes']}\n\n")

        if resultadoRegulaFalsi:
            f.write("\nMétodo Regula Falsi\n")
            f.write("=" * 30 + "\n")
            f.write("Tabela de Iterações\n\n")
            f.write(f"{'Iteracao':<12} {'a':<12} {'b':<12} {'x':<12} {'f(a)':<12} {'f(b)':<12} {'f(x)':<12} {'Erro':<12}\n")
            f.write("=" * 86 + "\n")

            for res in resultadosRegulaFalsi['resultados']:
                f.write(f"{res['iteracao']:<12} {res['a']:<12.6f} {res['b']:<12.6f} "
                        f"{res['x']:<12.6f} {res['f(a)']:<12.6f} {res['f(b)']:<12.6f} {res['f(x)']:<12.6f} {res['erro']:<12.6f}\n")

            f.write("\nResultado\n")
            f.write(f"Raiz: {resultadoRegulaFalsi['raiz']:.6f}\n")
            f.write(f"f(raiz): {resultadoRegulaFalsi['f_raiz']:.6f}\n")
            f.write(f"Erro final: {resultadoRegulaFalsi['erro_final']:.6f}\n")
            f.write(f"Quantia de iteracoes: {resultadoRegulaFalsi['iteracoes']}\n\n")

        # Comparação final
        f.write("\nComparação entre os Métodos\n")
        f.write("=" * 90 + "\n")
        if resultadosBisseccao and resultadosMil and resultadosNewton and resultadosSecante and resultadosRegulaFalsi:
            f.write(f"{'Parâmetro':<20} {'Bissecção':<15} {'MIL':<15} {'Newton':<15} {'Secante':<15} {'Regula Falsi':<15}\n")
            f.write("=" * 90 + "\n")
            f.write(f"{'Raiz':<20} {resultadosBisseccao['raiz']:<15.8f} {resultadosMil['raiz']:<15.8f} {resultadosNewton['raiz']:<15.8f} {resultadosSecante['raiz']:<15.8f} {resultadosRegulaFalsi['raiz']:<15.8f}\n")
            f.write(f"{'f(raiz)':<20} {resultadosBisseccao['f_raiz']:<15.8f} {resultadosMil['f_raiz']:<15.8f} {resultadosNewton['f_raiz']:<15.8f} {resultadosSecante['f_raiz']:<15.8f} {resultadosRegulaFalsi['f_raiz']:<15.8f}\n")
            f.write(
                f"{'Erro final':<20} {resultadosBisseccao['erro_final']:<15.8f} {resultadosMil['erro_final']:<15.8f} {resultadosNewton['erro_final']:<15.8f} {resultadosSecante['erro_final']:<15.8f} {resultadosRegulaFalsi['erro_final']:<15.8f}\n")
            f.write(f"{'Iterações':<20} {resultadosBisseccao['iteracoes']:<15} {resultadosMil['iteracoes']:<15} {resultadosNewton['iteracoes']:<15} {resultadosSecante['iteracoes']:<15} {resultadosRegulaFalsi['iteracoes']:<15}\n")



if __name__ == "__main__":
    linhas = lerArquivo("funcao.txt")

    if linhas:
        if len(linhas) >= 7:
            funcao_str = linhas[0]
            a = float(linhas[1])
            b = float(linhas[2])
            delta = float(linhas[3])
            n = int(linhas[4])
            phi_str = linhas[5]
            derivada = linhas[6]

            x0Secante = 1
            x1Secante = 2

            x0 = 1.5

            ponto_teste = (a + b) / 2
            resultado_teste = Funcao(ponto_teste, funcao_str)

            if resultado_teste is not None:
                print(f"\nTeste da função no ponto {ponto_teste}: {resultado_teste}")
                resultados_bisseccao = Bisseccao(funcao_str, a, b, delta, n)
                resultados_mil = MIL(funcao_str, phi_str, x0, delta, n)
                resultados_newton = Newton(funcao_str, derivada, x0, delta, n)
                resultadosSecante = Secante(funcao_str, x0Secante, x1Secante, delta, n)
                resultadosRegulaFalsi = RegulaFalsi(funcao_str, a, b, delta, delta, n)

                if resultados_bisseccao or resultados_mil:
                    salvar_resultados_txt(resultados_bisseccao, resultados_mil, resultados_newton, resultadosSecante, resultadosRegulaFalsi)
                    print(f"\nResultados salvos em 'resultados_comparacao.txt'")

            else:
                print("Erro na função")
        else:
            print("O arquivo deve ter pelo menos 6 linhas:")
    else:
        print("Não foi possível ler o arquivo")
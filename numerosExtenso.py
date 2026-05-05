extenso = ('zero', 'um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove', 'dez', 'onze',
           'doze', 'treze', 'quatorze', 'quinze', 'dezesseis', 'dezessete', 'dezoito', 'dezenove', 'vinte')

númeroPessoa = int(input('Digite um número entre 0 a 20: '))
while not (0 <= númeroPessoa <= 20):
    númeroPessoa = int(
        input('Tente novamente. Digite um número entre 0 a 20: '))

for cont in range(0, len(extenso)):
    if númeroPessoa == cont:
        print(f'Você digitou o número {extenso[cont]}')

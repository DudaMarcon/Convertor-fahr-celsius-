#Primeiro fazer as opções para o usuario escolher(como se fosse um mini menu)
print('=============Qual opção você escolhe?===============\n')
resp = int(input('1 - Converter fahrenheit para celsius\n2 - Converter celsius para fahrenheit\n'))
print('====================================================')


if resp == 1:
    #O float é a variavel que aceita números decimais, então ele que aceita o valor das temperaturas
    fahr = float(input('Digite a temperatura em fahrenheit: '))
    cels = (fahr - 32) * 5/9 # Aqui está a conta que converte o fahrenheit para celsius
    print('A temperatura em celsius é', cels,'°C')#E aqui fala o valor para o usuario
    print('====================================================')

elif resp == 2:
    cels = float(input('Digite a temperatura em celsius: '))
    fahr =(cels * 9/5) + 32# e aqui converte celcius para fahrenheit
    print('A temperatura em Fahrenheit é', fahr, '°F')
    print('====================================================')#Isso é só estético


else: # E aqui é a mensagem que aparece caso o usuario escolha uma opção que não existe
    print('Opção inválida!')
    print('====================================================')



def saludo(nombre):
    print(f"hola,{nombre}")

saludo("juan")
saludo("maria")


def saludo(nombre):
    print(f"hola,{nombre}")

saludo("sair")
  
def suma(a,b):
    return  a+b

resultado = suma(5,3)
print(resultado)


def par_impar(numero):
     if numero % 2 == 0:
      print("par")

     else:
          print("impar")

par_impar(11)


cuadrado =  lambda x:x ** 3
print(cuadrado(5))

variable_global = 20


def funcion2():
    print(variable_global)

print(variable_global)
         
        

 
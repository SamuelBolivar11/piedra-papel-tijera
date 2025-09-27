from random import randint

inicio=0

while inicio==0:
    jugador=input("Escoge entre Piedra(R), Papel(P) y Tijera(T)")
    
    if jugador=="R":
        eleccion="🪨"
        inicio=1
        
    elif jugador=="P":
        eleccion="📄"
        inicio=1
        
    elif jugador=="T":
        eleccion="✂️"
        inicio=1
        
    else:
        print("Haz ingresando el comando mal, vuelve a escoger")
        
computadora=randint(1,3)

if computadora==1:
    eleccion1="🪨"
    
elif computadora==2:
    eleccion1="📄"
    
else:
    eleccion1="✂️"
    
if eleccion=="🪨" and eleccion1=="🪨":
    print("has empatado")
elif eleccion=="🪨" and eleccion1=="📄":
    print("Has perdido")
elif eleccion=="🪨" and eleccion1=="✂️":
    print("Has ganado")
    
if eleccion=="📄" and eleccion1=="📄":
    print("has empatado")
elif eleccion=="📄" and eleccion1=="✂️":
    print("Has perdido")
elif eleccion=="📄" and eleccion1=="🪨":
    print("Has ganado")
    
if eleccion=="✂️" and eleccion1=="✂️":
    print("has empatado")
elif eleccion=="✂️" and eleccion1=="🪨":
    print("Has perdido")
elif eleccion=="✂️" and eleccion1=="📄":
    print("Has ganado")
from mpi4py import MPI
import sys

def main():
    
    #Inicialización de MPI
    comunicador = MPI.COMM_WORLD
    
    mi_rango = comunicador.Get_rank()
    
    num_procs = comunicador.Get_size()

    # Minimo 2 procesos
    if num_procs < 2:
        if mi_rango == 0:
            print("Error: Este programa requiere al menos 2 procesos.")
        sys.exit(1)

    #Comunicación Punto a Punto
    if mi_rango == 0:
       
        mi_variable = 100
        print(f"[Proceso 0]: Enviando el valor {mi_variable} al Proceso 1...")
        
        comunicador.send(mi_variable, dest=1, tag=0)
        
    elif mi_rango == 1:
        valor_recibido = comunicador.recv(source=0, tag=0)
        
        print(f"[Proceso 1]: He recibido el valor {valor_recibido} desde el Proceso 0.")

if __name__ == "__main__":
    main()
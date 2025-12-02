def part1():
    line = open("input.txt").read().strip()

    sum = 0
    for rng in line.split(","):
        extrems = rng.split("-")


        for i in range(int(extrems[0]), int(extrems[1]) + 1):
            working_number = str(i)
            if (len(working_number)%2)==0:
                half = len(working_number)//2
                left = working_number[:half]
                right = working_number[half:]
        
                if left==right:
                    sum += int(working_number)
    
    print(f"Suma total: {sum}")


def part2():
    line = open("input.txt").read().strip()

    sum = 0
    for rng in line.split(","):
        extremos = rng.split("-")


        for i in range(int(extremos[0]), int(extremos[1]) + 1):
            working_number = str(i)

            # Crear cadenas de strings hasta la mitad y buscando si el / los siguientes caracteres coinciden con el resto de la cadena. Si todos coinciden, sumo el número.
            # Si no coinciden, paso al siguiente número.

            for j in range(1, len(working_number)//2 + 1):
                left = working_number[:j]
                right = working_number[j:]

                boolean_found = True
                for k in range(0, len(right), j):
                    if left != right[k:k+j]:
                        boolean_found = False
                        break
                
                if boolean_found:
                    sum += int(working_number)
                    print(f"El numeroe: {working_number} es valido :=)")
                    break
            

    print(f"Suma total: {sum}")

if __name__ == "__main__":
    part1()
    part2()
def load_file(source):
    coordinates = []
    i = -1

    try:
        with open(source, "r", encoding="utf-8") as file:
            lines = [line.strip() for line in file]
        for line in lines:
            if i > 0:
                coordinates.append(line)
            if line.startswith('y-'):
                i = i + 2
    except FileNotFoundError:
        return False

    reorder(coordinates)
    return True

def reorder (source):
    org_cords = []
    cord = 3

    # Slices a list into lists of size 3
    cords = [source[i : i + cord] for i in range(0, len(source), cord)]

    # Organizes [X, Char,Y] into [Y,X,Char]
    for cord in cords:
        org_cord = []
        org_cord.append(int(cord[2]))
        org_cord.append(int(cord[0]))
        org_cord.append(cord[1].strip())
        #print(org_cords)
        org_cords.append(org_cord)

    sorter(org_cords)
    return True
    
def sorter(source):
    sorted_cords = sorted(source)

    # Get the letter's size
    y_cor = sorted_cords[-1][0] # Letter High
    x_cor = sorted_cords[-1][1] # Lenght Printable
    """
    Don't modify this line neither it's corresp FUNCS It's working 

    printer(sorted_cords, y_cor, x_cor)
    """

    filled_list = filler_v3(sorted_cords, x_cor)
    reversa = reverser(filled_list)
    #printer_v2(filled_list, y_cor, x_cor)
    """Debugger"""
    transposed_list = driver(reversa)
    paper = line_maker(transposed_list)
    #debbuging_list(transposed_list, x_cor, y_cor)
    #debbuging_list(reversa, x_cor, y_cor)
    my_printer(paper)

def my_printer(my_dict):
    print("On:")
    for lines in my_dict:
        print("".join(my_dict[lines]))

def line_maker(my_list):
    lines = {}

    for sublist in my_list:
        line = sublist[0]
        block = sublist[2]

        if line not in lines:
            #print(f"creating: {line}")
            lines[line] = []

        lines[line].append(block)

    return lines

def driver(list):
    print_read =[]
    print_read = sorted(list, key=lambda x: (-x[0], x[1]))
    return print_read

def filler_v3(list, n_lines):
  # Store existing coordinates in a lookup dictionary: {(y, x): char}
  blocks = {(y, x): block for y, x, block in list}
  filled_list = []

  # Loop through every row (y = i) and every column (x = j)
  for y in range(n_lines):
    for x in range(n_lines + 1):
      # Get the character if (i, j) exists, otherwise default to a space " "
      block = blocks.get((y, x), "#")
      filled_list.append([y, x, block])

  return filled_list

def reverser(lista):
    lista_reversa = list(reversed(lista))
    return lista_reversa

def space_finder(list):
    for sub_list in list:
        space=0
    return space

def printer(source, min_size, max_size):
    typo = [["#" for _ in range(max_size + 1)] for _ in range(min_size + 1)]

    for y, x, pixel in source:
        typo[y][x] = pixel

    for line in reversed(typo):
        print("".join(line))

def printer_v2(source, min_size, max_size):
    # CREATES AN EMPTY MATRIX from the CALC of X, Y filled WITH "#"
    typo = [["#" for _ in range(max_size + 1)] for _ in range(min_size + 1)]

    # SUBSTITUES "#" for PIXEL when it exists in the SOURCE
    for y, x, pixel in source:
        typo[y][x] = pixel

    for line in reversed(typo):
        print("".join(line))

# DEBUGGER FUNCTION (TEMP)
def debbuging_list(coords,x,y):
    print(x)
    print(y)
    for coord in coords:
        print(coord)

"""Out of flux"""
def right_list_gen(list, n_lines):
    gen_lists = []
    for y in range(n_lines):
        for x in range(n_lines + 1):
            gen_list = []
            gen_list.append(y)
            gen_list.append(x)
            gen_list.append('')
            gen_lists.append(gen_list)
    return gen_lists

def empty_x_filler(list, n_lines):
    print("--------------------------")
    filled = []
    for y in range(n_lines):
        sub_list = list[y]
        n_sub_l = []
        for x in range(n_lines + 1):
            #print(f'{sub_list}<--original')
            if (sub_list[0] == y) and (sub_list[1] == x):
                n_sub_l = sub_list
                print(f'{n_sub_l};{sub_list}<-----copying')
            else:
                if (sub_list[0] == y) and (sub_list[1] < x) and (y != x):
                    build_list = []
                    build_list.append(y)
                    build_list.append(x)
                    build_list.append(' ')
                    n_sub_l = build_list
                    print(f'{n_sub_l};{sub_list}<--------inserting')
                else:
                    print(f'{n_sub_l};{sub_list}<--------trying')

    print("--------------------------")

def filler(coords, max_y):
  # Store existing coordinates in a lookup dictionary: {(y, x): char}
  existing = {(y, x): char for y, x, char in coords}
  filled_list = []

  # Loop through every row (y = i) and every column (x = j)
  for i in range(max_y + 1):
    for j in range(max_y + 1):
      # Get the character if (i, j) exists, otherwise default to a space " "
      char = existing.get((i, j), "#")
      filled_list.append([i, j, char])
  return filled_list

def filler_v2(list, gtr):
  filled_list = []
  for sub_list in list:
    for y in range(gtr):
        new_sub_list = []
        if not y == sub_list[0]:
            new_sub_list.append(y)
    filled_list.append(new_sub_list)

  return filled_list